from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class PTZMoveRequest(BaseModel):
    pan: float = Field(default=0.0, ge=-1.0, le=1.0)
    tilt: float = Field(default=0.0, ge=-1.0, le=1.0)
    zoom: float = Field(default=0.0, ge=-1.0, le=1.0)
    duration_ms: int = Field(default=300, ge=1)
    reason: str = Field(default="")


class PTZMoveCommand(BaseModel):
    pan: float
    tilt: float
    zoom: float
    duration_ms: int
    reason: str = ""


class ManualPTZMoveRequest(BaseModel):
    direction: Literal["left", "right", "up", "down", "zoom_in", "zoom_out"]
    angle_degrees: float = Field(default=5.0, gt=0.0)
    speed: float = Field(default=0.1, gt=0.0, le=1.0)


class PTZStatus(BaseModel):
    backend: str
    is_moving: bool = False
    pan: float = 0.0
    tilt: float = 0.0
    zoom: float = 0.0
    active_preset: str | None = None
    emergency_stop: bool = False
    last_action: str | None = None


class CommandRequest(BaseModel):
    command: str = Field(..., min_length=1)


class ActionResult(BaseModel):
    ok: bool
    action: str
    status: PTZStatus
    message: str = ""


class DirectorRequest(BaseModel):
    command: str = Field(..., min_length=1)
    use_frame: bool = False


class DirectorDecision(BaseModel):
    action: str
    reason: str
    move: PTZMoveRequest | None = None
    preset: str | None = None
    needs_frame: bool = False
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)


class SceneObservation(BaseModel):
    subject: str
    position: str
    activity: str = ""


class TargetSelection(BaseModel):
    subject: str
    position: str
    rationale: str
    confidence: float = Field(ge=0.0, le=1.0)
    bounding_box: "NormalizedBoundingBox | None" = None


class NormalizedBoundingBox(BaseModel):
    x: float = Field(ge=0.0, le=1.0)
    y: float = Field(ge=0.0, le=1.0)
    width: float = Field(gt=0.0, le=1.0)
    height: float = Field(gt=0.0, le=1.0)


class CameraSuggestion(BaseModel):
    pan: Literal["left", "right", "hold"]
    tilt: Literal["up", "down", "hold"]
    zoom: Literal["in", "out", "hold"]
    strength: Literal["small", "medium"]
    reason: str
    requires_confirmation: Literal[True] = True


class SceneDescription(BaseModel):
    summary: str
    people_count: int = Field(ge=0)
    observations: list[SceneObservation] = Field(default_factory=list)
    framing: str = ""
    limitations: list[str] = Field(default_factory=list)
    target: TargetSelection | None = None
    camera_suggestion: CameraSuggestion | None = None


class CameraProposal(BaseModel):
    id: str
    move: PTZMoveRequest
    expires_at: datetime


class FollowStartRequest(BaseModel):
    command: str = Field(default="Folge der ausgewaehlten Person", min_length=1)
    confirm_live: bool = False
    max_duration_seconds: int = Field(default=30, ge=1, le=3600)
    max_corrections: int = Field(default=0, ge=0, le=1000)


class FollowStatus(BaseModel):
    is_active: bool = False
    target: str | None = None
    bounding_box: NormalizedBoundingBox | None = None
    frames_tracked: int = 0
    corrections: int = 0
    elapsed_seconds: float = 0.0
    max_duration_seconds: float = 30
    max_corrections: int = 0
    appearance_score: float | None = None
    appearance_failures: int = 0
    last_action: str | None = None
    last_error: str | None = None


class DirectorResult(BaseModel):
    ok: bool
    decision: DirectorDecision
    status: PTZStatus
    message: str = ""
    scene: SceneDescription | None = None
    proposal: CameraProposal | None = None


class HealthStatus(BaseModel):
    ok: bool
    service: str
    backend: str


class RuntimeConfigView(BaseModel):
    ptz_backend: str
    dry_run: bool
    obsbot_host: str
    obsbot_port: int
    obsbot_rest_port: int
    obsbot_transport: str
    obsbot_packet_format: str
    min_duration_ms: int
    max_duration_ms: int
    max_pan_speed: float
    max_tilt_speed: float
    max_zoom_speed: float
    openai_model: str
    vision_detail: str
    openai_timeout_seconds: float
    max_manual_angle_degrees: float


class FrameSourceStatus(BaseModel):
    is_running: bool
    has_frame: bool
    rtsp_url: str | None = None
    last_error: str | None = None


class PresetInfo(BaseModel):
    id: int
    name: str = ""
    pitch: float | None = None
    yaw: float | None = None
    roll: float | None = None
    ratio: float | None = None


class PresetListResult(BaseModel):
    ok: bool
    presets: list[PresetInfo]
    source: str
    message: str = ""


class PresetCallResult(BaseModel):
    ok: bool
    preset_id: int
    name: str | None = None
    message: str = ""


class PresetSetRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=64)


class PresetSetResult(BaseModel):
    ok: bool
    preset_id: int
    name: str
    encoded_name: str
    message: str = ""


class RestActionResult(BaseModel):
    ok: bool
    source: str
    message: str = ""
