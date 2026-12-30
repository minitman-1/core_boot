from fastapi.testclient import TestClient

from app.main import create_app


def test_frame_status_initially_stopped():
    client = TestClient(create_app())

    response = client.get("/frame/status")

    assert response.status_code == 200
    assert response.json() == {
        "is_running": False,
        "has_frame": False,
        "rtsp_url": None,
        "last_error": None,
    }


def test_frame_snapshot_without_frame_returns_404():
    client = TestClient(create_app())

    response = client.get("/frame/snapshot")

    assert response.status_code == 404
    assert response.json()["detail"] == "No frame available"
