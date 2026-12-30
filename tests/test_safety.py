import pytest

from app.models import PTZMoveRequest
from app.safety import SafetyLayer


def test_clamp_move_limits_speed_and_duration():
    safety = SafetyLayer()
    command = safety.clamp_move(
        PTZMoveRequest(pan=1.0, tilt=-1.0, zoom=1.0, duration_ms=5000)
    )

    assert command.pan == 0.4
    assert command.tilt == -0.3
    assert command.zoom == 0.2
    assert command.duration_ms == 1000


def test_rejects_unknown_preset():
    safety = SafetyLayer()

    with pytest.raises(ValueError, match="not allowed"):
        safety.validate_preset("kitchen")


def test_emergency_stop_blocks_motion():
    safety = SafetyLayer()
    safety.set_emergency_stop(True)

    with pytest.raises(ValueError, match="Emergency stop"):
        safety.clamp_move(PTZMoveRequest(pan=0.1))
