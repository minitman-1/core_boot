from app.models import PTZMoveCommand
from app.ptz.mock import MockPTZController


def test_mock_move_and_stop():
    controller = MockPTZController()

    moved = controller.move(PTZMoveCommand(pan=0.2, tilt=0.0, zoom=0.0, duration_ms=100))
    assert moved.is_moving is True
    assert moved.pan == 0.2

    stopped = controller.stop()
    assert stopped.is_moving is False
    assert stopped.pan == 0.0
    assert stopped.last_action == "stop"


def test_mock_goto_preset():
    controller = MockPTZController()

    status = controller.goto_preset("home")

    assert status.active_preset == "home"
    assert status.last_action == "preset home"
