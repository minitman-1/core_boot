from app.config import AppConfig, app_config
from app.ptz.base import PTZController
from app.ptz.dry_run import DryRunPTZController
from app.ptz.mock import MockPTZController
from app.ptz.obsbot_tail_air import ObsbotTailAirViscaController


def create_ptz_controller(config: AppConfig = app_config) -> PTZController:
    backend = config.ptz_backend.strip().lower()
    if backend == "mock":
        return MockPTZController()
    if backend == "obsbot":
        if config.dry_run:
            return DryRunPTZController(target_backend="obsbot")
        return ObsbotTailAirViscaController.from_config(config)
    raise ValueError(f"Unsupported PTZ backend: {config.ptz_backend}")
