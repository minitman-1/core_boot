from types import SimpleNamespace

import pytest

from app.config import AppConfig
from app.models import CameraSuggestion, SceneDescription, TargetSelection
from app.vision_director import OpenAIVisionDirector


class FakeResponses:
    def __init__(self):
        self.kwargs = None

    def parse(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(
            output_parsed=SceneDescription(
                summary="Eine Person sitzt im Raum.",
                people_count=1,
                framing="Totale",
                target=TargetSelection(
                    subject="Person",
                    position="rechts",
                    rationale="Vom Benutzer angefragtes Motiv",
                    confidence=0.9,
                ),
                camera_suggestion=CameraSuggestion(
                    pan="right",
                    tilt="hold",
                    zoom="in",
                    strength="small",
                    reason="Motiv liegt rechts und ist klein im Bild.",
                ),
            )
        )


def test_vision_director_sends_jpeg_and_returns_structured_scene():
    responses = FakeResponses()
    client = SimpleNamespace(responses=responses)
    director = OpenAIVisionDirector(
        config=AppConfig(openai_model="test-model", vision_detail="low"),
        client=client,
    )

    scene = director.describe(b"jpeg-bytes", "Was siehst du?")

    assert scene.people_count == 1
    assert scene.camera_suggestion is not None
    assert scene.camera_suggestion.requires_confirmation is True
    assert responses.kwargs["model"] == "test-model"
    image = responses.kwargs["input"][1]["content"][1]
    assert image["image_url"].startswith("data:image/jpeg;base64,")
    assert responses.kwargs["text_format"] is SceneDescription


def test_vision_director_rejects_empty_frame():
    director = OpenAIVisionDirector(client=SimpleNamespace())

    with pytest.raises(ValueError, match="camera frame is empty"):
        director.describe(b"", "Was siehst du?")
