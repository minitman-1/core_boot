import threading
import time
from collections.abc import Callable
from typing import Any

from app.frame_source import RtspFrameSource
from app.models import FollowStatus, NormalizedBoundingBox, PTZMoveRequest
from app.ptz.base import PTZController
from app.safety import SafetyLayer
from app.vision_director import OpenAIVisionDirector


class LocalFollowService:
    """Initialize a target with Vision, then track and correct locally."""

    def __init__(
        self,
        frame_source: RtspFrameSource,
        vision_director: OpenAIVisionDirector,
        safety: SafetyLayer,
        controller: PTZController,
        tracker_factory: Callable[[], Any] | None = None,
        correction_interval_seconds: float = 1.0,
        appearance_threshold: float = 0.25,
        appearance_failure_limit: int = 5,
    ):
        self.frame_source = frame_source
        self.vision_director = vision_director
        self.safety = safety
        self.controller = controller
        self.tracker_factory = tracker_factory
        self.correction_interval_seconds = correction_interval_seconds
        self.appearance_threshold = appearance_threshold
        self.appearance_failure_limit = appearance_failure_limit
        self._status = FollowStatus()
        self._tracker: Any = None
        self._thread: threading.Thread | None = None
        self._lock = threading.Lock()
        self._movement_lock = threading.Lock()
        self._started_at: float | None = None
        self._reference_histogram: Any = None
        self._appearance_failures = 0

    def start(
        self,
        command: str,
        confirm_live: bool = False,
        max_duration_seconds: float = 30,
        max_corrections: int = 0,
    ) -> FollowStatus:
        with self._lock:
            if self._status.is_active:
                raise ValueError("Follow mode is already active")

        if self.controller.get_status().backend == "obsbot" and not confirm_live:
            raise ValueError("Live follow mode requires explicit confirmation")

        frame = self.frame_source.get_latest_frame()
        jpeg = self.frame_source.get_frame_as_jpeg()
        if frame is None or jpeg is None:
            raise ValueError(self.frame_source.last_error or "No frame available")

        scene = self.vision_director.describe(jpeg, command)
        if scene.target is None or scene.target.bounding_box is None:
            raise ValueError("Vision did not return a trackable target bounding box")

        tracker = self._create_tracker()
        pixel_box = self._to_pixel_box(scene.target.bounding_box, frame.shape)
        initialized = tracker.init(frame, pixel_box)
        if initialized is False:
            raise ValueError("OpenCV could not initialize the target tracker")
        reference_histogram = self._appearance_histogram(frame, pixel_box)
        if reference_histogram is None:
            raise ValueError("Could not create a visual reference for the selected target")

        with self._lock:
            self._tracker = tracker
            self._reference_histogram = reference_histogram
            self._appearance_failures = 0
            self._status = FollowStatus(
                is_active=True,
                target=scene.target.subject,
                bounding_box=scene.target.bounding_box,
                last_action="tracker initialized",
                max_duration_seconds=max_duration_seconds,
                max_corrections=max_corrections,
            )
            self._started_at = time.monotonic()
            self._thread = threading.Thread(target=self._run, daemon=True)
            self._thread.start()
            return self._status.model_copy(deep=True)

    def stop(self) -> FollowStatus:
        with self._lock:
            self._status.is_active = False
            thread = self._thread
        if thread and thread is not threading.current_thread():
            thread.join(timeout=3.0)
        with self._movement_lock:
            self.controller.stop()
        with self._lock:
            self._status.last_action = "follow stopped"
            return self._status.model_copy(deep=True)

    def get_status(self) -> FollowStatus:
        with self._lock:
            return self._status.model_copy(deep=True)

    def _run(self) -> None:
        last_correction = 0.0
        while self.get_status().is_active:
            with self._lock:
                elapsed = time.monotonic() - (self._started_at or time.monotonic())
                self._status.elapsed_seconds = round(elapsed, 1)
                max_duration = self._status.max_duration_seconds
                max_corrections = self._status.max_corrections
                corrections = self._status.corrections
            if elapsed >= max_duration:
                self._halt("automatic stop: duration limit")
                break

            frame = self.frame_source.get_latest_frame()
            if frame is None:
                self._fail("Frame lost during follow mode")
                break
            try:
                ok, pixel_box = self._tracker.update(frame)
            except Exception as exc:
                self._fail(f"Tracker update failed: {exc}")
                break
            if not ok:
                self._fail("Target lost")
                break

            current_histogram = self._appearance_histogram(frame, pixel_box)
            appearance_score = self._appearance_score(
                self._reference_histogram,
                current_histogram,
            )
            if appearance_score < self.appearance_threshold:
                self._appearance_failures += 1
            else:
                self._appearance_failures = 0
            with self._lock:
                self._status.appearance_score = round(appearance_score, 3)
                self._status.appearance_failures = self._appearance_failures
            if self._appearance_failures >= self.appearance_failure_limit:
                self._fail("Target lost: appearance mismatch")
                break

            box = self._to_normalized_box(pixel_box, frame.shape)
            with self._lock:
                self._status.bounding_box = box
                self._status.frames_tracked += 1

            now = time.monotonic()
            move = self._correction_for(box)
            corrections_allowed = max_corrections > 0 and corrections < max_corrections
            if (
                move is not None
                and corrections_allowed
                and now - last_correction >= self.correction_interval_seconds
            ):
                try:
                    safe_command = self.safety.clamp_move(move)
                    with self._movement_lock:
                        self.controller.move(safe_command)
                        self.controller.stop()
                    with self._lock:
                        self._status.corrections += 1
                        self._status.last_action = move.reason
                    last_correction = now
                    if self.get_status().corrections >= max_corrections:
                        self._halt("automatic stop: correction limit")
                        break
                except Exception as exc:
                    self._fail(f"Follow correction failed: {exc}")
                    break
            time.sleep(0.1)

    def _create_tracker(self):
        if self.tracker_factory is not None:
            return self.tracker_factory()
        import cv2

        return cv2.TrackerMIL_create()

    def _fail(self, message: str) -> None:
        self._halt("follow halted", error=message)

    def _halt(self, action: str, error: str | None = None) -> None:
        with self._lock:
            self._status.is_active = False
            self._status.last_error = error
            self._status.last_action = action
        with self._movement_lock:
            self.controller.stop()

    @staticmethod
    def _correction_for(box: NormalizedBoundingBox) -> PTZMoveRequest | None:
        center_x = box.x + box.width / 2
        center_y = box.y + box.height / 2
        pan = -0.10 if center_x < 0.38 else 0.10 if center_x > 0.62 else 0.0
        tilt = 0.08 if center_y < 0.35 else -0.08 if center_y > 0.65 else 0.0
        if pan == tilt == 0:
            return None
        return PTZMoveRequest(
            pan=pan,
            tilt=tilt,
            duration_ms=180,
            reason=f"follow correction center=({center_x:.2f},{center_y:.2f})",
        )

    @staticmethod
    def _to_pixel_box(box: NormalizedBoundingBox, shape) -> tuple[int, int, int, int]:
        height, width = shape[:2]
        x = max(0, min(width - 2, int(box.x * width)))
        y = max(0, min(height - 2, int(box.y * height)))
        box_width = max(2, min(width - x, int(box.width * width)))
        box_height = max(2, min(height - y, int(box.height * height)))
        return x, y, box_width, box_height

    @staticmethod
    def _to_normalized_box(pixel_box, shape) -> NormalizedBoundingBox:
        height, width = shape[:2]
        x, y, box_width, box_height = pixel_box
        return NormalizedBoundingBox(
            x=max(0.0, min(1.0, float(x) / width)),
            y=max(0.0, min(1.0, float(y) / height)),
            width=max(0.001, min(1.0, float(box_width) / width)),
            height=max(0.001, min(1.0, float(box_height) / height)),
        )

    @staticmethod
    def _appearance_histogram(frame, pixel_box):
        import cv2

        x, y, box_width, box_height = LocalFollowService._clamp_pixel_box(
            pixel_box, frame.shape
        )
        roi = frame[y : y + box_height, x : x + box_width]
        if roi.size == 0:
            return None
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        histogram = cv2.calcHist(
            [hsv], [0, 1, 2], None, [12, 12, 12], [0, 180, 0, 256, 0, 256]
        )
        return cv2.normalize(histogram, histogram, alpha=1, norm_type=cv2.NORM_L1)

    @staticmethod
    def _appearance_score(reference, current) -> float:
        if reference is None or current is None:
            return 0.0
        import cv2

        distance = cv2.compareHist(reference, current, cv2.HISTCMP_BHATTACHARYYA)
        return max(0.0, min(1.0, 1.0 - float(distance)))

    @staticmethod
    def _clamp_pixel_box(pixel_box, shape) -> tuple[int, int, int, int]:
        height, width = shape[:2]
        x, y, box_width, box_height = (int(round(value)) for value in pixel_box)
        x = max(0, min(width - 1, x))
        y = max(0, min(height - 1, y))
        box_width = max(1, min(width - x, box_width))
        box_height = max(1, min(height - y, box_height))
        return x, y, box_width, box_height
