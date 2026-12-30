import base64
import json
import urllib.error
import urllib.request

from app.config import AppConfig, app_config
from app.models import (
    PresetCallResult,
    PresetInfo,
    PresetListResult,
    PresetSetResult,
    RestActionResult,
)


class ObsbotRestClient:
    """Small REST client for OBSBOT SDK endpoints not covered by VISCA."""

    def __init__(self, config: AppConfig = app_config):
        self.config = config
        self.last_error: str | None = None

    @property
    def base_url(self) -> str:
        return f"http://{self.config.obsbot_host}:{self.config.obsbot_rest_port}/camera/sdk"

    @property
    def named_preset_ids(self) -> dict[str, int]:
        return {
            "home": self.config.preset_id_home,
            "door": self.config.preset_id_door,
            "whiteboard": self.config.preset_id_whiteboard,
            "speaker_area": self.config.preset_id_speaker_area,
            "desk": self.config.preset_id_desk,
            "wide": self.config.preset_id_wide,
        }

    def get_presets(self) -> PresetListResult:
        try:
            data = self._request_json("GET", "/ptz/preset")
            raw_presets = data.get("presetlist", data.get("presetList", []))
            presets = [self._parse_preset(item) for item in raw_presets]
            self.last_error = None
            return PresetListResult(ok=True, presets=presets, source="obsbot-rest")
        except ValueError as exc:
            self.last_error = str(exc)
            return PresetListResult(ok=False, presets=[], source="obsbot-rest", message=str(exc))

    def call_preset(self, preset_id: int, name: str | None = None) -> PresetCallResult:
        payload = {"operation": "call", "id": preset_id, "name": name or ""}
        try:
            self._request_json("PUT", "/ptz/preset", payload)
            self.last_error = None
            return PresetCallResult(ok=True, preset_id=preset_id, name=name)
        except ValueError as exc:
            self.last_error = str(exc)
            return PresetCallResult(ok=False, preset_id=preset_id, name=name, message=str(exc))

    def call_named_preset(self, name: str) -> PresetCallResult:
        normalized = name.strip().lower()
        if normalized not in self.named_preset_ids:
            return PresetCallResult(
                ok=False,
                preset_id=-1,
                name=name,
                message=f"Unknown named preset: {name}",
            )
        return self.call_preset(self.named_preset_ids[normalized], normalized)

    def set_preset(self, preset_id: int, name: str) -> PresetSetResult:
        encoded_name = self._encode_name(name)
        payload = {"operation": "set", "id": preset_id, "name": encoded_name}
        try:
            self._request_json("PUT", "/ptz/preset", payload)
            self.last_error = None
            return PresetSetResult(
                ok=True,
                preset_id=preset_id,
                name=name,
                encoded_name=encoded_name,
            )
        except ValueError as exc:
            self.last_error = str(exc)
            return PresetSetResult(
                ok=False,
                preset_id=preset_id,
                name=name,
                encoded_name=encoded_name,
                message=str(exc),
            )

    def reset_ptz(self) -> RestActionResult:
        try:
            self._request_json("POST", "/ptz/reset")
            self.last_error = None
            return RestActionResult(ok=True, source="obsbot-rest")
        except ValueError as exc:
            self.last_error = str(exc)
            return RestActionResult(ok=False, source="obsbot-rest", message=str(exc))

    def _request_json(self, method: str, path: str, payload: dict | None = None) -> dict:
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        request = urllib.request.Request(
            f"{self.base_url}{path}",
            data=data,
            headers={"Content-Type": "application/json"},
            method=method,
        )
        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                body = response.read().decode("utf-8")
                if response.status != 200:
                    raise ValueError(f"OBSBOT REST returned HTTP {response.status}")
                return json.loads(body) if body else {}
        except urllib.error.URLError as exc:
            raise ValueError(f"OBSBOT REST not reachable: {exc.reason}") from exc
        except json.JSONDecodeError as exc:
            raise ValueError("OBSBOT REST returned invalid JSON") from exc

    def _parse_preset(self, raw: dict) -> PresetInfo:
        return PresetInfo(
            id=int(raw.get("id", -1)),
            name=self._decode_name(str(raw.get("name", ""))),
            pitch=raw.get("pitch"),
            yaw=raw.get("yaw"),
            roll=raw.get("roll"),
            ratio=raw.get("ratio"),
        )

    @staticmethod
    def _decode_name(raw_name: str) -> str:
        if not raw_name:
            return ""
        try:
            decoded = base64.b64decode(raw_name.strip(), validate=True)
            return decoded.decode("utf-8")
        except Exception:
            return raw_name

    @staticmethod
    def _encode_name(name: str) -> str:
        return base64.b64encode(name.encode("utf-8")).decode("ascii")
