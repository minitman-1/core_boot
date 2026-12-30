from abc import ABC, abstractmethod

from app.models import PTZMoveCommand, PTZStatus


class PTZController(ABC):
    @abstractmethod
    def move(self, command: PTZMoveCommand) -> PTZStatus:
        """Move the camera for a bounded duration."""

    @abstractmethod
    def stop(self) -> PTZStatus:
        """Stop camera motion immediately."""

    @abstractmethod
    def goto_preset(self, name: str) -> PTZStatus:
        """Move camera to a named preset."""

    @abstractmethod
    def get_status(self) -> PTZStatus:
        """Return the latest controller status."""
