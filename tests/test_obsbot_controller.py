from unittest.mock import patch

from app.config import AppConfig
from app.models import PTZMoveCommand
from app.ptz.dry_run import DryRunPTZController
from app.ptz.factory import create_ptz_controller
from app.ptz.mock import MockPTZController
from app.ptz.obsbot_tail_air import ObsbotTailAirViscaController


class FakeSocket:
    def __init__(self, *args, **kwargs):
        self.timeout = None
        self.sent: list[tuple[bytes, tuple[str, int]]] = []

    def settimeout(self, timeout):
        self.timeout = timeout

    def sendto(self, packet, address):
        self.sent.append((packet, address))

    def recvfrom(self, size):
        return b"\x90\x41\xff", ("192.168.0.105", 52381)

    def close(self):
        pass


def test_factory_defaults_to_mock_backend():
    controller = create_ptz_controller(AppConfig(ptz_backend="mock"))

    assert isinstance(controller, MockPTZController)


def test_factory_uses_dry_run_for_obsbot_by_default():
    controller = create_ptz_controller(AppConfig(ptz_backend="obsbot"))

    assert isinstance(controller, DryRunPTZController)
    assert controller.get_status().backend == "obsbot-dry-run"


def test_factory_can_create_armed_obsbot_backend():
    with patch("socket.socket", return_value=FakeSocket()):
        controller = create_ptz_controller(AppConfig(ptz_backend="obsbot", dry_run=False))

    assert isinstance(controller, ObsbotTailAirViscaController)


def test_dry_run_obsbot_does_not_open_socket_or_send_packets():
    with patch("socket.socket") as socket_factory:
        controller = create_ptz_controller(AppConfig(ptz_backend="obsbot"))

    controller.move(PTZMoveCommand(pan=0.2, tilt=0.0, zoom=0.0, duration_ms=1))
    controller.stop()

    socket_factory.assert_not_called()
    assert controller.get_status().last_action == "dry-run stop"


def test_obsbot_send_command_uses_encapsulated_packet():
    fake_socket = FakeSocket()
    with patch("socket.socket", return_value=fake_socket):
        controller = ObsbotTailAirViscaController("192.168.0.105")

    response = controller.send_command("PTZ_STOP")

    assert response == b"\x90\x41\xff"
    packet, address = fake_socket.sent[0]
    assert address == ("192.168.0.105", 52381)
    assert packet[:2] == b"\x01\x00"
    assert packet[8:] == bytes.fromhex("8101060100000303FF")


def test_obsbot_move_disables_tracking_and_sends_pan_then_stop():
    fake_socket = FakeSocket()
    with patch("socket.socket", return_value=fake_socket):
        controller = ObsbotTailAirViscaController("192.168.0.105")

    controller.move(PTZMoveCommand(pan=-0.2, tilt=0.0, zoom=0.0, duration_ms=1))
    controller.stop()

    payloads = [packet[8:].hex().upper() for packet, _addr in fake_socket.sent]
    assert payloads == [
        "8101047D0201FF",
        "8101060110100103FF",
        "8101060100000303FF",
        "8101040700FF",
    ]


def test_obsbot_move_can_send_tilt_up():
    fake_socket = FakeSocket()
    with patch("socket.socket", return_value=fake_socket):
        controller = ObsbotTailAirViscaController("192.168.0.105")

    controller.move(PTZMoveCommand(pan=0.0, tilt=0.2, zoom=0.0, duration_ms=1))

    payloads = [packet[8:].hex().upper() for packet, _addr in fake_socket.sent]
    assert payloads == [
        "8101047D0201FF",
        "8101060110100301FF",
    ]


def test_obsbot_move_can_send_diagonal():
    fake_socket = FakeSocket()
    with patch("socket.socket", return_value=fake_socket):
        controller = ObsbotTailAirViscaController("192.168.0.105")

    controller.move(PTZMoveCommand(pan=0.2, tilt=-0.2, zoom=0.0, duration_ms=1))

    payloads = [packet[8:].hex().upper() for packet, _addr in fake_socket.sent]
    assert payloads == [
        "8101047D0201FF",
        "8101060110100202FF",
    ]
