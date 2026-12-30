from fastapi.testclient import TestClient

from app.main import create_app
from app.models import (
    CameraSuggestion,
    FollowStatus,
    FrameSourceStatus,
    SceneDescription,
    TargetSelection,
)
from app.ptz.mock import MockPTZController


class FakeFrameSource:
    last_error = None

    def get_status(self):
        return FrameSourceStatus(is_running=True, has_frame=True)

    def get_frame_as_jpeg(self):
        return b"jpeg"


class FakeVisionDirector:
    def describe(self, jpeg, user_command):
        assert jpeg == b"jpeg"
        assert user_command == "Was siehst du?"
        return SceneDescription(
            summary="Eine Person sitzt am Tisch.",
            people_count=1,
            framing="Totale",
            target=TargetSelection(
                subject="Person",
                position="links",
                rationale="Angefragtes Motiv",
                confidence=0.9,
            ),
            camera_suggestion=CameraSuggestion(
                pan="left",
                tilt="hold",
                zoom="in",
                strength="small",
                reason="Person sitzt links im Bild.",
            ),
        )


class FakeFollowService:
    def __init__(self):
        self.status = FollowStatus()

    def start(
        self,
        command,
        confirm_live=False,
        max_duration_seconds=30,
        max_corrections=0,
    ):
        self.status = FollowStatus(
            is_active=True,
            target="Person",
            last_action=f"started: {command}",
            max_duration_seconds=max_duration_seconds,
            max_corrections=max_corrections,
        )
        return self.status

    def stop(self):
        self.status.is_active = False
        self.status.last_action = "follow stopped"
        return self.status

    def get_status(self):
        return self.status


def test_status_endpoint():
    client = TestClient(create_app())

    response = client.get("/ptz/status")

    assert response.status_code == 200
    assert response.json()["backend"] == "mock"


def test_ui_index_served_at_root():
    client = TestClient(create_app())

    response = client.get("/")

    assert response.status_code == 200
    assert "AI Tail Air Director" in response.text


def test_health_endpoint_shows_backend():
    client = TestClient(create_app())

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "ok": True,
        "service": "ai-tail-air-director",
        "backend": "mock",
    }


def test_config_endpoint_exposes_runtime_view():
    client = TestClient(create_app())

    response = client.get("/config")

    assert response.status_code == 200
    body = response.json()
    assert body["ptz_backend"] == "mock"
    assert body["obsbot_port"] == 52381
    assert body["obsbot_packet_format"] == "encapsulated_visca"


def test_command_left_maps_to_move_and_stops():
    client = TestClient(create_app())

    response = client.post("/command", json={"command": "left"})

    assert response.status_code == 200
    body = response.json()
    assert body["action"] == "ptz_move"
    assert body["status"]["is_moving"] is False
    assert body["status"]["last_action"] == "stop"
    assert body["status"]["pan"] == 0.0


def test_manual_ptz_accepts_angle_and_speed():
    controller = MockPTZController()
    client = TestClient(create_app(ptz_controller_override=controller))

    response = client.post(
        "/ptz/manual",
        json={"direction": "right", "angle_degrees": 5, "speed": 0.2},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["action"] == "ptz_manual"
    assert "5 degrees" in body["message"]
    assert controller.history[0].startswith("move pan=0.2")
    assert controller.history[1] == "stop"


def test_manual_ptz_rejects_angle_above_runtime_limit():
    client = TestClient(create_app())

    response = client.post(
        "/ptz/manual",
        json={"direction": "right", "angle_degrees": 99, "speed": 0.1},
    )

    assert response.status_code == 400
    assert "at most" in response.json()["detail"]


def test_preset_endpoint_accepts_home():
    client = TestClient(create_app())

    response = client.post("/ptz/preset/home")

    assert response.status_code == 200
    assert response.json()["status"]["active_preset"] == "home"


def test_ptz_reset_endpoint_simulates_neutral_position_in_mock():
    controller = MockPTZController()
    client = TestClient(create_app(ptz_controller_override=controller))

    response = client.post("/ptz/reset")

    assert response.status_code == 200
    body = response.json()
    assert body["action"] == "ptz_reset"
    assert body["status"]["last_action"] == "ptz reset simulated"
    assert body["status"]["pan"] == 0.0
    assert body["status"]["tilt"] == 0.0
    assert body["status"]["zoom"] == 0.0


def test_command_nullstellung_maps_to_ptz_reset():
    client = TestClient(create_app())

    response = client.post("/command", json={"command": "nullstellung"})

    assert response.status_code == 200
    assert response.json()["action"] == "ptz_reset"


def test_unknown_command_returns_400():
    client = TestClient(create_app())

    response = client.post("/command", json={"command": "dance"})

    assert response.status_code == 400


def test_director_command_executes_simple_move():
    client = TestClient(create_app())

    response = client.post("/director/command", json={"command": "right"})

    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert body["decision"]["action"] == "ptz_move"
    assert body["status"]["last_action"] == "stop"


def test_director_visual_question_does_not_move_camera():
    client = TestClient(create_app())

    response = client.post("/director/command", json={"command": "Was siehst du?"})

    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is False
    assert body["decision"]["action"] == "describe_frame"
    assert body["decision"]["needs_frame"] is True


def test_director_visual_question_returns_scene_without_moving_camera():
    controller = MockPTZController()
    client = TestClient(
        create_app(
            frame_source_override=FakeFrameSource(),
            vision_director_override=FakeVisionDirector(),
            ptz_controller_override=controller,
        )
    )

    response = client.post("/director/command", json={"command": "Was siehst du?"})

    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert body["scene"]["people_count"] == 1
    assert body["scene"]["camera_suggestion"]["pan"] == "left"
    assert body["scene"]["camera_suggestion"]["requires_confirmation"] is True
    assert body["status"]["last_action"] is None
    assert body["proposal"]["move"]["pan"] < 0
    assert controller.history == []

    confirm = client.post(
        f"/director/proposals/{body['proposal']['id']}/confirm"
    )

    assert confirm.status_code == 200
    assert confirm.json()["action"] == "director_proposal_confirmed"
    assert controller.history[0].startswith("move pan=")
    assert controller.history[1] == "stop"

    repeated = client.post(
        f"/director/proposals/{body['proposal']['id']}/confirm"
    )
    assert repeated.status_code == 404


def test_director_proposal_can_be_discarded_without_movement():
    controller = MockPTZController()
    client = TestClient(
        create_app(
            frame_source_override=FakeFrameSource(),
            vision_director_override=FakeVisionDirector(),
            ptz_controller_override=controller,
        )
    )
    result = client.post(
        "/director/command", json={"command": "Was siehst du?"}
    ).json()

    cancelled = client.post(
        f"/director/proposals/{result['proposal']['id']}/cancel"
    )

    assert cancelled.status_code == 200
    assert cancelled.json()["action"] == "director_proposal_cancelled"
    assert controller.history == []


def test_presets_endpoint_handles_camera_state():
    client = TestClient(create_app())

    response = client.get("/presets")

    assert response.status_code in {200, 503}


def test_follow_api_starts_reports_and_stops():
    follow = FakeFollowService()
    client = TestClient(create_app(follow_service_override=follow))

    started = client.post(
        "/follow/start",
        json={"command": "Folge der Person", "confirm_live": False},
    )
    status = client.get("/follow/status")
    stopped = client.post("/follow/stop")

    assert started.status_code == 200
    assert started.json()["is_active"] is True
    assert started.json()["max_duration_seconds"] == 30
    assert started.json()["max_corrections"] == 0
    assert status.json()["target"] == "Person"
    assert stopped.json()["is_active"] is False


def test_preset_id_call_validates_range():
    client = TestClient(create_app())

    response = client.post("/presets/999/call")

    assert response.status_code == 400


def test_preset_set_validates_range():
    client = TestClient(create_app())

    response = client.post("/presets/999/set", json={"name": "Home"})

    assert response.status_code == 400


def test_preset_set_validates_body():
    client = TestClient(create_app())

    response = client.post("/presets/0/set", json={"name": ""})

    assert response.status_code == 422
