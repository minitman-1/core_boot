import json
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from app.config import AppConfig, app_config
from app.models import FrameSourceStatus


class RtspFrameSource:
    """Lazy RTSP frame source for snapshots and future AI vision calls."""

    def __init__(self, config: AppConfig = app_config):
        self.config = config
        self.rtsp_url: str | None = None
        self.cap: Any = None
        self.frame: Any = None
        self.is_running = False
        self.thread: threading.Thread | None = None
        self.lock = threading.Lock()
        self.last_error: str | None = None

    @property
    def rest_base_url(self) -> str:
        return f"http://{self.config.obsbot_host}:{self.config.obsbot_rest_port}/camera/sdk"

    def start(self) -> bool:
        if self.is_running:
            return True

        cv2 = self._import_cv2()
        if cv2 is None:
            return False

        if not self._enable_rtsp_mode():
            return False

        time.sleep(self.config.rtsp_startup_delay_seconds)

        self.rtsp_url = self._fetch_rtsp_url()
        if not self.rtsp_url:
            self.last_error = "No RTSP URL returned by camera"
            return False

        self.cap = cv2.VideoCapture(self.rtsp_url)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        if not self.cap.isOpened():
            self.last_error = f"Could not open RTSP stream: {self.rtsp_url}"
            return False

        self.is_running = True
        self.thread = threading.Thread(target=self._update_loop, daemon=True)
        self.thread.start()
        self.last_error = None
        return True

    def stop(self) -> None:
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=2.0)
        if self.cap:
            self.cap.release()
        self.cap = None

    def get_latest_frame(self):
        with self.lock:
            return self.frame

    def get_frame_as_jpeg(self) -> bytes | None:
        frame = self.get_latest_frame()
        if frame is None:
            self.last_error = "No frame available"
            return None
        cv2 = self._import_cv2()
        if cv2 is None:
            return None
        ok, buffer = cv2.imencode(".jpg", frame)
        if not ok:
            self.last_error = "Could not encode frame as JPEG"
            return None
        self.last_error = None
        return buffer.tobytes()

    def save_snapshot(self, path: str | Path) -> bool:
        jpeg = self.get_frame_as_jpeg()
        if jpeg is None:
            return False
        Path(path).write_bytes(jpeg)
        return True

    def get_status(self) -> FrameSourceStatus:
        return FrameSourceStatus(
            is_running=self.is_running,
            has_frame=self.frame is not None,
            rtsp_url=self.rtsp_url,
            last_error=self.last_error,
        )

    def _update_loop(self) -> None:
        while self.is_running:
            ret, frame = self.cap.read()
            if not ret:
                self.last_error = "Frame loss or stream interruption"
                time.sleep(0.1)
                continue
            with self.lock:
                self.frame = frame
            self.last_error = None

    def _enable_rtsp_mode(self) -> bool:
        url = f"{self.rest_base_url}/ndi-rtsp/control"
        payload = json.dumps({"control": "rtsp"}).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="PUT",
        )
        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                if response.status == 200:
                    self.last_error = None
                    return True
                self.last_error = f"RTSP activation returned HTTP {response.status}"
                return False
        except urllib.error.URLError as exc:
            self.last_error = f"REST API not reachable: {exc.reason}"
            return False

    def _fetch_rtsp_url(self) -> str:
        url = f"{self.rest_base_url}/ndi-rtsp/rtspurl"
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                data = json.loads(response.read().decode("utf-8"))
                return data.get("url", "")
        except urllib.error.URLError as exc:
            self.last_error = f"Could not fetch RTSP URL: {exc.reason}"
            return ""

    def _import_cv2(self):
        try:
            import cv2

            return cv2
        except ImportError:
            self.last_error = "OpenCV is not installed. Install opencv-python to use RTSP frames."
            return None
