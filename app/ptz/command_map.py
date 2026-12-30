from config.obsbot_specs import VISCA_MATRIX


def get_visca_payload(command_name: str) -> bytes:
    try:
        raw_hex = VISCA_MATRIX[command_name]["hex"]
    except KeyError as exc:
        raise ValueError(f"Unknown VISCA command: {command_name}") from exc
    return bytes.fromhex(raw_hex)
