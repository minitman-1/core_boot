from pathlib import Path

from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.ai_director import RuleBasedAIDirector
from app.command_mapper import map_text_command
from app.config import app_config
from app.frame_source import RtspFrameSource
from app.follow_service import LocalFollowService
from app.models import (
    ActionResult,
    CommandRequest,
    DirectorRequest,
    DirectorResult,
    FrameSourceStatus,
    FollowStartRequest,
    FollowStatus,
    HealthStatus,
    ManualPTZMoveRequest,
    PTZMoveRequest,
    PTZStatus,
    PresetCallResult,
    PresetListResult,
    PresetSetRequest,
    PresetSetResult,
    RuntimeConfigView,
)
from app.obsbot_rest import ObsbotRestClient
from app.proposal_store import CameraProposalStore
from app.ptz.base import PTZController
from app.ptz.factory import create_ptz_controller
from app.safety import SafetyLayer
from app.vision_director import OpenAIVisionDirector


def create_app(
    *,
    frame_source_override: RtspFrameSource | None = None,
    vision_director_override: OpenAIVisionDirector | None = None,
    ptz_controller_override: PTZController | None = None,
    follow_service_override: LocalFollowService | None = None,
) -> FastAPI:
    app = FastAPI(title="AI Tail Air Director", version="0.10.0")
    static_dir = Path(__file__).parent / "static"
    app.mount("/static", StaticFiles(directory=static_dir), name="static")
    safety = SafetyLayer()
    controller = ptz_controller_override or create_ptz_controller()
    frame_source = frame_source_override or RtspFrameSource()
    director = RuleBasedAIDirector()
    vision_director = vision_director_override or OpenAIVisionDirector()
    obsbot_rest = ObsbotRestClient()
    proposal_store = CameraProposalStore()
    follow_service = follow_service_override or LocalFollowService(
        frame_source=frame_source,
        vision_director=vision_director,
        safety=safety,
        controller=controller,
    )

    def goto_preset(name: str) -> PTZStatus:
        if controller.get_status().backend == "obsbot":
            rest_result = obsbot_rest.call_named_preset(name)
            if not rest_result.ok:
                raise ValueError(rest_result.message)
            status = controller.get_status()
            status.active_preset = name
            status.last_action = f"preset {name}"
            return status
        return controller.goto_preset(name)

    def reset_ptz_to_neutral() -> PTZStatus:
        if follow_service.get_status().is_active:
            follow_service.stop()
        if controller.get_status().backend == "obsbot":
            rest_result = obsbot_rest.reset_ptz()
            if not rest_result.ok:
                raise ValueError(rest_result.message)
            status = controller.get_status()
            status.is_moving = False
            status.pan = 0.0
            status.tilt = 0.0
            status.zoom = 0.0
            status.active_preset = None
            status.last_action = "ptz reset"
            return status
        status = controller.stop()
        status.active_preset = None
        status.last_action = "ptz reset simulated"
        return status

    def manual_request_to_move(request: ManualPTZMoveRequest) -> PTZMoveRequest:
        if request.angle_degrees > app_config.max_manual_angle_degrees:
            raise ValueError(
                "Manual PTZ angle must be at most "
                f"{app_config.max_manual_angle_degrees:g} degrees"
            )
        ratio = request.angle_degrees / app_config.max_manual_angle_degrees
        duration_ms = round(
            app_config.min_duration_ms
            + ratio * (app_config.max_duration_ms - app_config.min_duration_ms)
        )
        pan = 0.0
        tilt = 0.0
        zoom = 0.0
        if request.direction == "left":
            pan = -request.speed
        elif request.direction == "right":
            pan = request.speed
        elif request.direction == "up":
            tilt = request.speed
        elif request.direction == "down":
            tilt = -request.speed
        elif request.direction == "zoom_in":
            zoom = request.speed
        elif request.direction == "zoom_out":
            zoom = -request.speed
        return PTZMoveRequest(
            pan=pan,
            tilt=tilt,
            zoom=zoom,
            duration_ms=duration_ms,
            reason=(
                f"manual {request.direction} "
                f"angle={request.angle_degrees:g} speed={request.speed:g}"
            ),
        )

    @app.get("/health", response_model=HealthStatus)
    def health() -> HealthStatus:
        return HealthStatus(
            ok=True,
            service="ai-tail-air-director",
            backend=controller.get_status().backend,
        )

    @app.get("/", include_in_schema=False)
    def ui_index() -> FileResponse:
        return FileResponse(static_dir / "index.html")

    @app.get("/config", response_model=RuntimeConfigView)
    def runtime_config() -> RuntimeConfigView:
        return RuntimeConfigView(
            ptz_backend=app_config.ptz_backend,
            dry_run=app_config.dry_run,
            obsbot_host=app_config.obsbot_host,
            obsbot_port=app_config.obsbot_port,
            obsbot_rest_port=app_config.obsbot_rest_port,
            obsbot_transport=app_config.obsbot_transport,
            obsbot_packet_format=app_config.obsbot_packet_format,
            min_duration_ms=app_config.min_duration_ms,
            max_duration_ms=app_config.max_duration_ms,
            max_pan_speed=app_config.max_pan_speed,
            max_tilt_speed=app_config.max_tilt_speed,
            max_zoom_speed=app_config.max_zoom_speed,
            openai_model=app_config.openai_model,
            vision_detail=app_config.vision_detail,
            openai_timeout_seconds=app_config.openai_timeout_seconds,
            max_manual_angle_degrees=app_config.max_manual_angle_degrees,
        )

    @app.post("/frame/start", response_model=FrameSourceStatus)
    def frame_start() -> FrameSourceStatus:
        if not frame_source.start():
            raise HTTPException(status_code=503, detail=frame_source.last_error)
        return frame_source.get_status()

    @app.post("/frame/stop", response_model=FrameSourceStatus)
    def frame_stop() -> FrameSourceStatus:
        frame_source.stop()
        return frame_source.get_status()

    @app.get("/frame/status", response_model=FrameSourceStatus)
    def frame_status() -> FrameSourceStatus:
        return frame_source.get_status()

    @app.post("/follow/start", response_model=FollowStatus)
    def follow_start(request: FollowStartRequest) -> FollowStatus:
        try:
            return follow_service.start(
                request.command,
                request.confirm_live,
                request.max_duration_seconds,
                request.max_corrections,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post("/follow/stop", response_model=FollowStatus)
    def follow_stop() -> FollowStatus:
        return follow_service.stop()

    @app.get("/follow/status", response_model=FollowStatus)
    def follow_status() -> FollowStatus:
        return follow_service.get_status()

    @app.get("/frame/snapshot")
    def frame_snapshot() -> Response:
        jpeg = frame_source.get_frame_as_jpeg()
        if jpeg is None:
            raise HTTPException(status_code=404, detail=frame_source.last_error)
        return Response(content=jpeg, media_type="image/jpeg")

    @app.post("/ptz/move", response_model=ActionResult)
    def ptz_move(request: PTZMoveRequest) -> ActionResult:
        try:
            safe_command = safety.clamp_move(request)
            controller.move(safe_command)
            status = controller.stop()
            status.emergency_stop = safety.emergency_stop
            return ActionResult(ok=True, action="ptz_move", status=status)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post("/ptz/manual", response_model=ActionResult)
    def ptz_manual(request: ManualPTZMoveRequest) -> ActionResult:
        try:
            move_request = manual_request_to_move(request)
            safe_command = safety.clamp_move(move_request)
            controller.move(safe_command)
            status = controller.stop()
            status.emergency_stop = safety.emergency_stop
            return ActionResult(
                ok=True,
                action="ptz_manual",
                status=status,
                message=(
                    f"Manual PTZ {request.direction}: "
                    f"{request.angle_degrees:g} degrees at speed {request.speed:g}."
                ),
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post("/ptz/stop", response_model=ActionResult)
    def ptz_stop() -> ActionResult:
        if follow_service.get_status().is_active:
            follow_service.stop()
        status = controller.stop()
        status.emergency_stop = safety.emergency_stop
        return ActionResult(ok=True, action="ptz_stop", status=status)

    @app.post("/ptz/reset", response_model=ActionResult)
    def ptz_reset() -> ActionResult:
        try:
            status = reset_ptz_to_neutral()
            status.emergency_stop = safety.emergency_stop
            return ActionResult(
                ok=True,
                action="ptz_reset",
                status=status,
                message="PTZ reset/neutral position command sent.",
            )
        except ValueError as exc:
            raise HTTPException(status_code=503, detail=str(exc)) from exc

    @app.post("/ptz/preset/{name}", response_model=ActionResult)
    def ptz_preset(name: str) -> ActionResult:
        try:
            preset = safety.validate_preset(name)
            status = goto_preset(preset)
            status.emergency_stop = safety.emergency_stop
            return ActionResult(ok=True, action="ptz_goto_preset", status=status)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.get("/presets", response_model=PresetListResult)
    def presets() -> PresetListResult:
        result = obsbot_rest.get_presets()
        if not result.ok:
            raise HTTPException(status_code=503, detail=result.message)
        return result

    @app.post("/presets/{preset_id}/call", response_model=PresetCallResult)
    def preset_call(preset_id: int) -> PresetCallResult:
        if preset_id < 0 or preset_id > 254:
            raise HTTPException(status_code=400, detail="Preset id must be between 0 and 254")
        result = obsbot_rest.call_preset(preset_id)
        if not result.ok:
            raise HTTPException(status_code=503, detail=result.message)
        return result

    @app.post("/presets/{preset_id}/set", response_model=PresetSetResult)
    def preset_set(preset_id: int, request: PresetSetRequest) -> PresetSetResult:
        if preset_id < 0 or preset_id > 254:
            raise HTTPException(status_code=400, detail="Preset id must be between 0 and 254")
        result = obsbot_rest.set_preset(preset_id, request.name)
        if not result.ok:
            raise HTTPException(status_code=503, detail=result.message)
        return result

    @app.get("/ptz/status", response_model=PTZStatus)
    def ptz_status() -> PTZStatus:
        status = controller.get_status()
        status.emergency_stop = safety.emergency_stop
        return status

    @app.post("/command", response_model=ActionResult)
    def command(request: CommandRequest) -> ActionResult:
        try:
            action, payload = map_text_command(request.command)
            if action == "stop":
                status = controller.stop()
                status.emergency_stop = safety.emergency_stop
                return ActionResult(ok=True, action="ptz_stop", status=status)
            if action == "reset":
                status = reset_ptz_to_neutral()
                status.emergency_stop = safety.emergency_stop
                return ActionResult(ok=True, action="ptz_reset", status=status)
            if action == "preset":
                preset = safety.validate_preset(str(payload))
                status = goto_preset(preset)
                status.emergency_stop = safety.emergency_stop
                return ActionResult(ok=True, action="ptz_goto_preset", status=status)
            if action == "move":
                safe_command = safety.clamp_move(payload)  # type: ignore[arg-type]
                controller.move(safe_command)
                status = controller.stop()
                status.emergency_stop = safety.emergency_stop
                return ActionResult(ok=True, action="ptz_move", status=status)
            raise ValueError(f"Unsupported mapped action: {action}")
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post("/director/command", response_model=DirectorResult)
    def director_command(request: DirectorRequest) -> DirectorResult:
        try:
            decision = director.decide(
                request.command,
                has_frame=frame_source.get_status().has_frame,
            )
            if decision.action == "describe_frame":
                status = controller.get_status()
                status.emergency_stop = safety.emergency_stop
                jpeg = frame_source.get_frame_as_jpeg()
                if jpeg is None:
                    return DirectorResult(
                        ok=False,
                        decision=decision,
                        status=status,
                        message=frame_source.last_error or "No frame available",
                    )
                try:
                    scene = vision_director.describe(jpeg, request.command)
                except Exception as exc:
                    raise HTTPException(
                        status_code=503,
                        detail=f"Vision analysis failed: {exc}",
                    ) from exc
                return DirectorResult(
                    ok=True,
                    decision=decision,
                    status=status,
                    message=scene.summary,
                    scene=scene,
                    proposal=(
                        proposal_store.create(scene.camera_suggestion)
                        if scene.camera_suggestion is not None
                        else None
                    ),
                )
            if decision.action == "ptz_stop":
                status = controller.stop()
                status.emergency_stop = safety.emergency_stop
                return DirectorResult(ok=True, decision=decision, status=status)
            if decision.action == "ptz_goto_preset":
                preset = safety.validate_preset(str(decision.preset))
                status = goto_preset(preset)
                status.emergency_stop = safety.emergency_stop
                return DirectorResult(ok=True, decision=decision, status=status)
            if decision.action == "ptz_move":
                if decision.move is None:
                    raise ValueError("Director move decision did not include a move payload")
                safe_command = safety.clamp_move(decision.move)
                controller.move(safe_command)
                status = controller.stop()
                status.emergency_stop = safety.emergency_stop
                return DirectorResult(ok=True, decision=decision, status=status)
            raise ValueError(f"Unsupported director decision: {decision.action}")
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post(
        "/director/proposals/{proposal_id}/confirm",
        response_model=ActionResult,
    )
    def confirm_director_proposal(proposal_id: str) -> ActionResult:
        try:
            proposal = proposal_store.consume(proposal_id)
        except ValueError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        try:
            safe_command = safety.clamp_move(proposal.move)
            controller.move(safe_command)
            status = controller.stop()
            status.emergency_stop = safety.emergency_stop
            return ActionResult(
                ok=True,
                action="director_proposal_confirmed",
                status=status,
                message="Confirmed camera proposal executed through the safety layer.",
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post(
        "/director/proposals/{proposal_id}/cancel",
        response_model=ActionResult,
    )
    def cancel_director_proposal(proposal_id: str) -> ActionResult:
        try:
            proposal_store.cancel(proposal_id)
            status = controller.get_status()
            status.emergency_stop = safety.emergency_stop
            return ActionResult(
                ok=True,
                action="director_proposal_cancelled",
                status=status,
                message="Camera proposal discarded without movement.",
            )
        except ValueError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    return app


app = create_app()
