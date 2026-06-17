# C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot\utils\logger.py

import logging
import os
from pathlib import Path
from datetime import datetime

def get_logger(name: str) -> logging.Logger:
    """
    Gibt einen konfigurierten Logger zurück, der gleichzeitig in die Konsole
    und in eine tagesaktuelle Logdatei unter logs/ schreibt.
    """
    log_dir = Path(__file__).resolve().parents[1] / "logs"
    log_dir.mkdir(exist_ok=True)

    log_filename = log_dir / f"core_booth_{datetime.now().strftime('%Y-%m-%d')}.log"

    logger = logging.getLogger(name)

    # Doppeltes Hinzufügen von Handlern verhindern (z.B. bei Reload)
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S"
    )

    # Konsolen-Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # Datei-Handler
    file_handler = logging.FileHandler(log_filename, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
