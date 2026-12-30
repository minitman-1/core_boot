import socket
import time

from app.config import AppConfig
from app.models import PTZMoveCommand, PTZStatus
from app.ptz.base import PTZController
from app.ptz.command_map import get_visca_payload
from app.ptz.visca_packet import ViscaPacketBuilder


class ObsbotTailAirViscaController(PTZController):
    """OBSBOT Tail Air controller using VISCA-over-IP."""

    def __init__(
        self,
        host: str,
        port: int = 52381,
        packet_format: str = "encapsulated_visca",
        timeout_seconds: float = 1.5,
        transport: str = "udp",
    ):
        if transport.lower() != "udp":
            raise ValueError("Only UDP transport is implemented for OBSBOT Tail Air")
        self.host = host
        self.port = port
        self.packet_format = packet_format
        self.timeout_seconds = timeout_seconds
        self.transport = transport.lower()
        self.packet_builder = ViscaPacketBuilder()
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.socket.settimeout(timeout_seconds)
        self._status = PTZStatus(backend="obsbot")
        self.last_response_hex: str | None = None
        self.ai_tracking_active = True

    @classmethod
    def from_config(cls, config: AppConfig) -> "ObsbotTailAirViscaController":
        return cls(
            host=config.obsbot_host,
            port=config.obsbot_port,
            packet_format=config.obsbot_packet_format,
            timeout_seconds=config.obsbot_timeout_seconds,
            transport=config.obsbot_transport,
        )

    def move(self, command: PTZMoveCommand) -> PTZStatus:
        if self.ai_tracking_active:
            self.send_command("AI_TRACKING_OFF")
            self.ai_tracking_active = False

        for command_name in self._movement_command_names(command):
            self.send_command(command_name)

        self._status.is_moving = True
        self._status.pan = command.pan
        self._status.tilt = command.tilt
        self._status.zoom = command.zoom
        self._status.active_preset = None
        self._status.last_action = (
            f"move pan={command.pan} tilt={command.tilt} "
            f"zoom={command.zoom} duration_ms={command.duration_ms}"
        )

        time.sleep(command.duration_ms / 1000)
        return self.get_status()

    def stop(self) -> PTZStatus:
        self.send_command("PTZ_STOP")
        self.send_command("ZOOM_STOP")
        self._status.is_moving = False
        self._status.pan = 0.0
        self._status.tilt = 0.0
        self._status.zoom = 0.0
        self._status.last_action = "stop"
        return self.get_status()

    def goto_preset(self, name: str) -> PTZStatus:
        raise ValueError(f"Preset '{name}' is not implemented for OBSBOT Tail Air yet")

    def get_status(self) -> PTZStatus:
        return self._status.model_copy()

    def send_command(self, command_name: str) -> bytes | None:
        payload = get_visca_payload(command_name)
        return self.send_raw(payload)

    def send_raw(self, payload: bytes) -> bytes | None:
        packet = self.packet_builder.build(payload, self.packet_format)
        self.socket.sendto(packet, (self.host, self.port))
        try:
            response, _addr = self.socket.recvfrom(1024)
            self.last_response_hex = response.hex().upper()
            return response
        except socket.timeout:
            self.last_response_hex = None
            return None

    def close(self) -> None:
        self.socket.close()

    @staticmethod
    def _movement_command_names(command: PTZMoveCommand) -> list[str]:
        names: list[str] = []
        pan_direction = "LEFT" if command.pan < 0 else "RIGHT" if command.pan > 0 else ""
        tilt_direction = "UP" if command.tilt > 0 else "DOWN" if command.tilt < 0 else ""

        if pan_direction and tilt_direction:
            names.append(f"PAN_{pan_direction}_TILT_{tilt_direction}")
        elif pan_direction:
            names.append(f"PAN_{pan_direction}")
        elif tilt_direction:
            names.append(f"TILT_{tilt_direction}")

        if command.zoom > 0:
            names.append("ZOOM_IN")
        elif command.zoom < 0:
            names.append("ZOOM_OUT")

        if not names:
            names.append("PTZ_STOP")
        return names
