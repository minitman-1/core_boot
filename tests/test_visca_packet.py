from app.ptz.command_map import get_visca_payload
from app.ptz.visca_packet import ViscaPacketBuilder, ViscaPacketFormat


def test_raw_packet_returns_payload():
    payload = bytes.fromhex("8101060100000303FF")
    builder = ViscaPacketBuilder()

    assert builder.build(payload, ViscaPacketFormat.RAW_VISCA) == payload


def test_encapsulated_packet_adds_header_and_sequence():
    payload = bytes.fromhex("8101060100000303FF")
    builder = ViscaPacketBuilder(sequence_number=7)

    packet = builder.build(payload, ViscaPacketFormat.ENCAPSULATED_VISCA)

    assert packet[:2] == b"\x01\x00"
    assert packet[2:4] == len(payload).to_bytes(2, byteorder="big")
    assert packet[4:8] == (7).to_bytes(4, byteorder="big")
    assert packet[8:] == payload
    assert builder.sequence_number == 8


def test_command_map_reads_existing_obsbot_specs():
    payload = get_visca_payload("PTZ_STOP")

    assert payload == bytes.fromhex("8101060100000303FF")


def test_command_map_contains_tilt_commands():
    assert get_visca_payload("TILT_UP") == bytes.fromhex("8101060110100301FF")
    assert get_visca_payload("TILT_DOWN") == bytes.fromhex("8101060110100302FF")
