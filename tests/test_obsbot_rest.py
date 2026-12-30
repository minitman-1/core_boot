import json
from unittest.mock import patch

from app.config import AppConfig
from app.obsbot_rest import ObsbotRestClient


class FakeResponse:
    def __init__(self, payload: dict):
        self.status = 200
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


def test_get_presets_parses_camera_response_and_decodes_name():
    payload = {
        "presetList": [
            {
                "id": 0,
                "name": "SG9tZQ==",
                "pitch": 1.0,
                "yaw": 2.0,
                "roll": 0.0,
                "ratio": 1.5,
            }
        ]
    }
    with patch("urllib.request.urlopen", return_value=FakeResponse(payload)):
        result = ObsbotRestClient().get_presets()

    assert result.ok is True
    assert result.presets[0].id == 0
    assert result.presets[0].name == "Home"
    assert result.presets[0].ratio == 1.5


def test_get_presets_accepts_base64_name_with_newline():
    payload = {"presetList": [{"id": 1, "name": "UDI=\n"}]}
    with patch("urllib.request.urlopen", return_value=FakeResponse(payload)):
        result = ObsbotRestClient().get_presets()

    assert result.ok is True
    assert result.presets[0].name == "P2"


def test_call_preset_sends_call_operation():
    seen = {}

    def fake_urlopen(request, timeout):
        seen["method"] = request.get_method()
        seen["url"] = request.full_url
        seen["body"] = json.loads(request.data.decode("utf-8"))
        return FakeResponse({})

    with patch("urllib.request.urlopen", side_effect=fake_urlopen):
        result = ObsbotRestClient().call_preset(3)

    assert result.ok is True
    assert seen["method"] == "PUT"
    assert seen["url"].endswith("/camera/sdk/ptz/preset")
    assert seen["body"] == {"operation": "call", "id": 3, "name": ""}


def test_call_named_preset_uses_configured_id():
    client = ObsbotRestClient(AppConfig(preset_id_home=7))
    with patch("urllib.request.urlopen", return_value=FakeResponse({})):
        result = client.call_named_preset("home")

    assert result.ok is True
    assert result.preset_id == 7


def test_set_preset_sends_base64_name():
    seen = {}

    def fake_urlopen(request, timeout):
        seen["method"] = request.get_method()
        seen["body"] = json.loads(request.data.decode("utf-8"))
        return FakeResponse({})

    with patch("urllib.request.urlopen", side_effect=fake_urlopen):
        result = ObsbotRestClient().set_preset(2, "Door")

    assert result.ok is True
    assert result.encoded_name == "RG9vcg=="
    assert seen["method"] == "PUT"
    assert seen["body"] == {"operation": "set", "id": 2, "name": "RG9vcg=="}


def test_reset_ptz_sends_rest_reset_command():
    seen = {}

    def fake_urlopen(request, timeout):
        seen["method"] = request.get_method()
        seen["url"] = request.full_url
        seen["body"] = request.data
        return FakeResponse({})

    with patch("urllib.request.urlopen", side_effect=fake_urlopen):
        result = ObsbotRestClient().reset_ptz()

    assert result.ok is True
    assert seen["method"] == "POST"
    assert seen["url"].endswith("/camera/sdk/ptz/reset")
    assert seen["body"] is None
