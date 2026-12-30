from app.models import PTZMoveCommand, PTZStatus
from app.ptz.base import PTZController


class DryRunPTZController(PTZController):
    """Controller that records intended hardware actions without sending packets."""

    def __init__(self, target_backend: str):
        self.target_backend = target_backend
        self._status = PTZStatus(backend=f"{target_backend}-dry-run")
        self.history: list[str] = []

    def move(self, command: PTZMoveCommand) -> PTZStatus:
        self._status.is_moving = True
        self._status.pan = command.pan
        self._status.tilt = command.tilt
        self._status.zoom = command.zoom
        self._status.active_preset = None
        self._status.last_action = (
            f"dry-run move pan={command.pan} tilt={command.tilt} "
            f"zoom={command.zoom} duration_ms={command.duration_ms}"
        )
        self.history.append(self._status.last_action)
        return self.get_status()

    def stop(self) -> PTZStatus:
        self._status.is_moving = False
        self._status.pan = 0.0
        self._status.tilt = 0.0
        self._status.zoom = 0.0
        self._status.last_action = "dry-run stop"
        self.history.append(self._status.last_action)
        return self.get_status()

    def goto_preset(self, name: str) -> PTZStatus:
        self._status.is_moving = False
        self._status.pan = 0.0
        self._status.tilt = 0.0
        self._status.zoom = 0.0
        self._status.active_preset = name
        self._status.last_action = f"dry-run preset {name}"
        self.history.append(self._status.last_action)
        return self.get_status()

    def get_status(self) -> PTZStatus:
        return self._status.model_copy()
