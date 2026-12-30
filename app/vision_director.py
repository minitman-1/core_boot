import base64
from typing import Any

from app.config import AppConfig, app_config
from app.models import SceneDescription


class OpenAIVisionDirector:
    """Describe one camera frame without producing executable PTZ actions."""

    def __init__(self, config: AppConfig = app_config, client: Any = None):
        self.config = config
        self._client = client

    def describe(self, jpeg: bytes, user_command: str) -> SceneDescription:
        if not jpeg:
            raise ValueError("The camera frame is empty")

        response = self.client.responses.parse(
            model=self.config.openai_model,
            input=[
                {
                    "role": "system",
                    "content": [
                        {
                            "type": "input_text",
                            "text": (
                                "You describe a live camera frame for a camera operator. "
                                "Answer in German. Report only visible facts, state uncertainty "
                                "in limitations, and do not identify people or infer sensitive "
                                "attributes. Never propose or execute camera movement."
                                " If the user asks to focus, center, frame, follow, or select a "
                                "visible subject, select one target and return only a semantic "
                                "camera suggestion. Use hold for axes that need no correction, "
                                "never use a strength above medium, and always require explicit "
                                "confirmation. For a selected target, include a normalized bounding "
                                "box (x, y, width, height from 0 to 1) around the visible subject. "
                                "Otherwise leave target and camera_suggestion null."
                            ),
                        }
                    ],
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "input_text", "text": user_command},
                        {
                            "type": "input_image",
                            "image_url": self._jpeg_data_url(jpeg),
                            "detail": self.config.vision_detail,
                        },
                    ],
                },
            ],
            text_format=SceneDescription,
        )
        if response.output_parsed is None:
            raise RuntimeError("OpenAI returned no structured scene description")
        return response.output_parsed

    @property
    def client(self):
        if self._client is None:
            try:
                from openai import OpenAI
            except ImportError as exc:
                raise RuntimeError(
                    "OpenAI SDK is not installed. Install the project requirements."
                ) from exc
            self._client = OpenAI(
                timeout=self.config.openai_timeout_seconds,
                max_retries=1,
            )
        return self._client

    @staticmethod
    def _jpeg_data_url(jpeg: bytes) -> str:
        encoded = base64.b64encode(jpeg).decode("ascii")
        return f"data:image/jpeg;base64,{encoded}"
