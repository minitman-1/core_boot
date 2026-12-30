from pydantic import Field
from pydantic_settings import BaseSettings


class AppConfig(BaseSettings):
    """Runtime settings for the AI Tail Air Director path."""

    ptz_backend: str = Field(default="mock", description="PTZ backend: mock or obsbot")
    dry_run: bool = Field(default=True, description="Prevent hardware movement when true")

    obsbot_host: str = Field(default="192.168.0.105")
    obsbot_port: int = Field(default=52381)
    obsbot_transport: str = Field(default="udp")
    obsbot_packet_format: str = Field(default="encapsulated_visca")
    obsbot_timeout_seconds: float = Field(default=1.5)
    obsbot_rest_port: int = Field(default=80)
    rtsp_startup_delay_seconds: float = Field(default=1.0)

    openai_model: str = Field(default="gpt-4.1-mini")
    vision_detail: str = Field(default="low")
    openai_timeout_seconds: float = Field(default=45.0, gt=0)

    max_pan_speed: float = Field(default=0.4)
    max_tilt_speed: float = Field(default=0.3)
    max_zoom_speed: float = Field(default=0.2)
    min_duration_ms: int = Field(default=50)
    max_duration_ms: int = Field(default=1000)
    max_manual_angle_degrees: float = Field(default=15.0)

    allowed_presets: tuple[str, ...] = (
        "home",
        "door",
        "whiteboard",
        "speaker_area",
        "desk",
        "wide",
    )
    preset_id_home: int = Field(default=0)
    preset_id_door: int = Field(default=1)
    preset_id_whiteboard: int = Field(default=2)
    preset_id_speaker_area: int = Field(default=3)
    preset_id_desk: int = Field(default=4)
    preset_id_wide: int = Field(default=5)


app_config = AppConfig()
