from app.command_mapper import map_text_command
from app.models import DirectorDecision, PTZMoveRequest


class RuleBasedAIDirector:
    """
    Placeholder for the future vision-capable AI director.

    It deliberately emits only abstract PTZ actions, never VISCA bytes or shell
    commands. The API and safety path can therefore be tested before OpenAI is
    connected.
    """

    def decide(self, user_command: str, has_frame: bool = False) -> DirectorDecision:
        command = user_command.strip()
        lowered = command.lower()

        if self._looks_like_visual_question(lowered):
            return DirectorDecision(
                action="describe_frame",
                reason="The user asked for visual understanding; a frame is required.",
                needs_frame=True,
                confidence=0.4 if not has_frame else 0.7,
            )

        action, payload = map_text_command(command)
        if action == "move":
            return DirectorDecision(
                action="ptz_move",
                move=payload,  # type: ignore[arg-type]
                reason=f"Mapped simple command '{command}' to a bounded PTZ move.",
            )
        if action == "stop":
            return DirectorDecision(
                action="ptz_stop",
                reason=f"Mapped simple command '{command}' to PTZ stop.",
            )
        if action == "preset":
            return DirectorDecision(
                action="ptz_goto_preset",
                preset=str(payload),
                reason=f"Mapped simple command '{command}' to a named preset.",
            )

        raise ValueError(f"Unsupported director action: {action}")

    @staticmethod
    def _looks_like_visual_question(command: str) -> bool:
        visual_markers = (
            "what do you see",
            "was siehst",
            "beschreib",
            "describe",
            "person",
            "sprecher",
            "whiteboard",
            "tür",
            "door",
            "left person",
            "person links",
            "fokussier",
            "focus",
            "zentrier",
            "center",
            "frame",
            "ausrichten",
            "verfolg",
            "follow",
            "target",
            "ziel",
        )
        return any(marker in command for marker in visual_markers)
