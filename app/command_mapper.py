from app.models import PTZMoveRequest


def map_text_command(command: str) -> tuple[str, PTZMoveRequest | str | None]:
    normalized = command.strip().lower()

    if normalized in {"stop", "halt", "stopp"}:
        return "stop", None
    if normalized in {"reset", "null", "nullstellung", "zero", "zentrieren"}:
        return "reset", None
    if normalized in {"home", "wide", "door", "whiteboard", "speaker_area", "desk"}:
        return "preset", normalized
    if normalized in {"left", "links"}:
        return "move", PTZMoveRequest(pan=-0.3, duration_ms=300, reason=command)
    if normalized in {"right", "rechts"}:
        return "move", PTZMoveRequest(pan=0.3, duration_ms=300, reason=command)
    if normalized in {"up", "hoch"}:
        return "move", PTZMoveRequest(tilt=0.2, duration_ms=300, reason=command)
    if normalized in {"down", "runter"}:
        return "move", PTZMoveRequest(tilt=-0.2, duration_ms=300, reason=command)
    if normalized in {"zoom in", "zoome rein", "reinzoomen"}:
        return "move", PTZMoveRequest(zoom=0.2, duration_ms=300, reason=command)
    if normalized in {"zoom out", "zoome raus", "rauszoomen"}:
        return "move", PTZMoveRequest(zoom=-0.2, duration_ms=300, reason=command)

    raise ValueError(f"Unknown command: {command}")
