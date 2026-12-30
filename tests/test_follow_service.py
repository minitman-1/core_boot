import pytest
import numpy as np
import time

from app.follow_service import LocalFollowService
from app.models import (
    FollowStartRequest,
    NormalizedBoundingBox,
    SceneDescription,
    TargetSelection,
    PTZStatus,
)
from app.ptz.mock import MockPTZController
from app.safety import SafetyLayer


def test_follow_correction_uses_dead_zone_and_expected_directions():
    centered = NormalizedBoundingBox(x=0.4, y=0.35, width=0.2, height=0.3)
    lower_right = NormalizedBoundingBox(x=0.8, y=0.8, width=0.1, height=0.1)

    assert LocalFollowService._correction_for(centered) is None
    correction = LocalFollowService._correction_for(lower_right)
    assert correction is not None
    assert correction.pan > 0
    assert correction.tilt < 0
    assert correction.duration_ms == 180


def test_live_follow_requires_explicit_confirmation_before_frame_or_ai_access():
    controller = MockPTZController()
    controller._status = PTZStatus(backend="obsbot")
    service = LocalFollowService(
        frame_source=None,  # type: ignore[arg-type]
        vision_director=None,  # type: ignore[arg-type]
        safety=SafetyLayer(),
        controller=controller,
    )

    with pytest.raises(ValueError, match="explicit confirmation"):
        service.start("Folge der Person", confirm_live=False)


def test_pixel_box_is_clamped_to_frame_bounds():
    box = NormalizedBoundingBox(x=0.95, y=0.9, width=0.5, height=0.5)

    pixel_box = LocalFollowService._to_pixel_box(box, (100, 200, 3))

    x, y, width, height = pixel_box
    assert x + width <= 200
    assert y + height <= 100


def test_appearance_score_distinguishes_same_target_from_different_region():
    red = np.full((40, 40, 3), (0, 0, 255), dtype=np.uint8)
    blue = np.full((40, 40, 3), (255, 0, 0), dtype=np.uint8)
    box = (0, 0, 40, 40)

    reference = LocalFollowService._appearance_histogram(red, box)
    same = LocalFollowService._appearance_histogram(red.copy(), box)
    different = LocalFollowService._appearance_histogram(blue, box)

    assert LocalFollowService._appearance_score(reference, same) > 0.99
    assert LocalFollowService._appearance_score(reference, different) < 0.1


class FakeFrameSource:
    last_error = None

    def __init__(self):
        self.frame = np.zeros((100, 200, 3), dtype=np.uint8)

    def get_latest_frame(self):
        return self.frame

    def get_frame_as_jpeg(self):
        return b"jpeg"


class FakeVisionDirector:
    def describe(self, jpeg, command):
        return SceneDescription(
            summary="Person rechts im Bild",
            people_count=1,
            target=TargetSelection(
                subject="Person",
                position="rechts",
                rationale="requested",
                confidence=1.0,
                bounding_box=NormalizedBoundingBox(
                    x=0.8, y=0.4, width=0.1, height=0.2
                ),
            ),
        )


class FakeTracker:
    def init(self, frame, box):
        return True

    def update(self, frame):
        return True, (160, 40, 20, 20)


class ChangingTracker(FakeTracker):
    def update(self, frame):
        frame[:] = (255, 0, 0)
        return True, (160, 40, 20, 20)


def make_service():
    return LocalFollowService(
        frame_source=FakeFrameSource(),
        vision_director=FakeVisionDirector(),
        safety=SafetyLayer(),
        controller=MockPTZController(),
        tracker_factory=FakeTracker,
        correction_interval_seconds=0,
    )


def wait_until_inactive(service, timeout=2.0):
    deadline = time.monotonic() + timeout
    while service.get_status().is_active and time.monotonic() < deadline:
        time.sleep(0.02)
    return service.get_status()


def test_follow_defaults_disable_ptz_corrections_and_stop_on_duration():
    request = FollowStartRequest()
    assert request.max_duration_seconds == 30
    assert request.max_corrections == 0

    service = make_service()
    service.start("Folge der Person", max_duration_seconds=0.15, max_corrections=0)
    status = wait_until_inactive(service)

    assert status.is_active is False
    assert status.corrections == 0
    assert status.last_action == "automatic stop: duration limit"


def test_follow_stops_after_configured_correction_limit():
    service = make_service()
    service.start("Folge der Person", max_duration_seconds=5, max_corrections=1)
    status = wait_until_inactive(service)

    assert status.is_active is False
    assert status.corrections == 1
    assert status.last_action == "automatic stop: correction limit"


def test_follow_stops_when_tracker_drifts_to_different_appearance():
    frame_source = FakeFrameSource()
    frame_source.frame[40:60, 160:180] = (0, 0, 255)
    service = LocalFollowService(
        frame_source=frame_source,
        vision_director=FakeVisionDirector(),
        safety=SafetyLayer(),
        controller=MockPTZController(),
        tracker_factory=ChangingTracker,
        correction_interval_seconds=0,
        appearance_threshold=0.25,
        appearance_failure_limit=3,
    )

    service.start("Folge der Person", max_duration_seconds=5, max_corrections=0)
    status = wait_until_inactive(service)

    assert status.is_active is False
    assert status.last_error == "Target lost: appearance mismatch"
    assert status.appearance_failures == 3
