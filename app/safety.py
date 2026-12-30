from dataclasses import dataclass, field

from app.config import AppConfig, app_config
from app.models import PTZMoveCommand, PTZMoveRequest


@dataclass
class SafetyLayer:
    config: AppConfig = field(default_factory=lambda: app_config)
    emergency_stop: bool = False

    def set_emergency_stop(self, enabled: bool) -> None:
        self.emergency_stop = enabled

    def assert_can_move(self) -> None:
        if self.emergency_stop:
            raise ValueError("Emergency stop is active")

    def clamp_move(self, request: PTZMoveRequest) -> PTZMoveCommand:
        self.assert_can_move()
        return PTZMoveCommand(
            pan=self._clamp(request.pan, -self.config.max_pan_speed, self.config.max_pan_speed),
            tilt=self._clamp(request.tilt, -self.config.max_tilt_speed, self.config.max_tilt_speed),
            zoom=self._clamp(request.zoom, -self.config.max_zoom_speed, self.config.max_zoom_speed),
            duration_ms=int(
                self._clamp(
                    request.duration_ms,
                    self.config.min_duration_ms,
                    self.config.max_duration_ms,
                )
            ),
            reason=request.reason,
        )

    def validate_preset(self, name: str) -> str:
        if self.emergency_stop:
            raise ValueError("Emergency stop is active")
        normalized = name.strip().lower()
        if normalized not in self.config.allowed_presets:
            allowed = ", ".join(self.config.allowed_presets)
            raise ValueError(f"Preset '{name}' is not allowed. Allowed presets: {allowed}")
        return normalized

    @staticmethod
    def _clamp(value: float, minimum: float, maximum: float) -> float:
        return max(minimum, min(maximum, value))
