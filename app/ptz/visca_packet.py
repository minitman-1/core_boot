from enum import StrEnum


class ViscaPacketFormat(StrEnum):
    RAW_VISCA = "raw_visca"
    ENCAPSULATED_VISCA = "encapsulated_visca"


class ViscaPacketBuilder:
    """Build raw or Sony-style encapsulated VISCA-over-IP packets."""

    def __init__(self, sequence_number: int = 1):
        self.sequence_number = sequence_number

    def build(self, payload: bytes, packet_format: ViscaPacketFormat | str) -> bytes:
        normalized_format = ViscaPacketFormat(packet_format)
        if normalized_format == ViscaPacketFormat.RAW_VISCA:
            return payload
        if normalized_format == ViscaPacketFormat.ENCAPSULATED_VISCA:
            return self._build_encapsulated(payload)
        raise ValueError(f"Unsupported VISCA packet format: {packet_format}")

    def _build_encapsulated(self, payload: bytes) -> bytes:
        payload_type = b"\x01\x00"
        payload_length = len(payload).to_bytes(2, byteorder="big")
        seq_bytes = self.sequence_number.to_bytes(4, byteorder="big")
        self.sequence_number += 1
        return payload_type + payload_length + seq_bytes + payload
