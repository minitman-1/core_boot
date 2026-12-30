import threading
from datetime import UTC, datetime, timedelta
from uuid import uuid4

from app.models import CameraProposal, CameraSuggestion, PTZMoveRequest


class CameraProposalStore:
    """Keep short-lived, one-time PTZ proposals in server memory."""

    def __init__(self, ttl_seconds: int = 60):
        self.ttl_seconds = ttl_seconds
        self._items: dict[str, CameraProposal] = {}
        self._lock = threading.Lock()

    def create(self, suggestion: CameraSuggestion) -> CameraProposal | None:
        move = self._to_move(suggestion)
        if move.pan == move.tilt == move.zoom == 0:
            return None

        proposal = CameraProposal(
            id=uuid4().hex,
            move=move,
            expires_at=datetime.now(UTC) + timedelta(seconds=self.ttl_seconds),
        )
        with self._lock:
            self._remove_expired()
            self._items[proposal.id] = proposal
        return proposal

    def consume(self, proposal_id: str) -> CameraProposal:
        with self._lock:
            proposal = self._items.pop(proposal_id, None)
        if proposal is None:
            raise ValueError("Camera proposal not found or already used")
        if proposal.expires_at <= datetime.now(UTC):
            raise ValueError("Camera proposal has expired")
        return proposal

    def cancel(self, proposal_id: str) -> None:
        with self._lock:
            proposal = self._items.pop(proposal_id, None)
        if proposal is None:
            raise ValueError("Camera proposal not found or already used")

    def _remove_expired(self) -> None:
        now = datetime.now(UTC)
        expired = [key for key, value in self._items.items() if value.expires_at <= now]
        for key in expired:
            del self._items[key]

    @staticmethod
    def _to_move(suggestion: CameraSuggestion) -> PTZMoveRequest:
        strength = suggestion.strength
        pan_speed = 0.12 if strength == "small" else 0.25
        tilt_speed = 0.10 if strength == "small" else 0.18
        zoom_speed = 0.08 if strength == "small" else 0.12
        duration_ms = 250 if strength == "small" else 400

        return PTZMoveRequest(
            pan={"left": -pan_speed, "right": pan_speed, "hold": 0.0}[suggestion.pan],
            tilt={"down": -tilt_speed, "up": tilt_speed, "hold": 0.0}[suggestion.tilt],
            zoom={"out": -zoom_speed, "in": zoom_speed, "hold": 0.0}[suggestion.zoom],
            duration_ms=duration_ms,
            reason=suggestion.reason,
        )
