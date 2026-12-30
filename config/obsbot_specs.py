# C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot\config\obsbot_specs.py

from typing import Dict

# Zurück auf den offiziellen Standard-Port laut Herstellertabelle!
DEFAULT_VISCA_PORT = 52381  
DEFAULT_RTSP_PORT = 554     

VISCA_MATRIX: Dict[str, Dict[str, any]] = {
    # --- AI TRACKING (Exakt nach deiner OBSBOT Tail Air Tabelle) ---
    "AI_TRACKING_OFF": {
        "hex": "81 01 04 7D 02 01 FF",  # Modus-Zuweisung laut Spezifikation
        "requires_ai_disabled": False,
        "description": "Deaktiviert das interne KI-Tracking"
    },
    "AI_TRACKING_ON": {
        "hex": "81 01 04 7D 02 00 FF",
        "requires_ai_disabled": False,
        "description": "Aktiviert das interne KI-Tracking"
    },
    
    # --- PAN / TILT MOVEMENT (vv=10 [Geschwindigkeit], ww=10) ---
    "PAN_RIGHT": {
        "hex": "81 01 06 01 10 10 02 03 FF",
        "requires_ai_disabled": True,
        "description": "Kamera nach rechts drehen"
    },
    "PAN_LEFT": {
        "hex": "81 01 06 01 10 10 01 03 FF",
        "requires_ai_disabled": True,
        "description": "Kamera nach links drehen"
    },
    "TILT_UP": {
        "hex": "81 01 06 01 10 10 03 01 FF",
        "requires_ai_disabled": True,
        "description": "Kamera nach oben neigen"
    },
    "TILT_DOWN": {
        "hex": "81 01 06 01 10 10 03 02 FF",
        "requires_ai_disabled": True,
        "description": "Kamera nach unten neigen"
    },
    "PAN_LEFT_TILT_UP": {
        "hex": "81 01 06 01 10 10 01 01 FF",
        "requires_ai_disabled": True,
        "description": "Kamera nach links oben bewegen"
    },
    "PAN_LEFT_TILT_DOWN": {
        "hex": "81 01 06 01 10 10 01 02 FF",
        "requires_ai_disabled": True,
        "description": "Kamera nach links unten bewegen"
    },
    "PAN_RIGHT_TILT_UP": {
        "hex": "81 01 06 01 10 10 02 01 FF",
        "requires_ai_disabled": True,
        "description": "Kamera nach rechts oben bewegen"
    },
    "PAN_RIGHT_TILT_DOWN": {
        "hex": "81 01 06 01 10 10 02 02 FF",
        "requires_ai_disabled": True,
        "description": "Kamera nach rechts unten bewegen"
    },
    "PTZ_STOP": {
        "hex": "81 01 06 01 00 00 03 03 FF",
        "requires_ai_disabled": False,
        "description": "Stoppt jede Achsenbewegung"
    },

    # --- ZOOM ---
    "ZOOM_IN": {
        "hex": "81 01 04 07 02 FF",
        "requires_ai_disabled": True,
        "description": "Zoom Tele (heranzoomen)"
    },
    "ZOOM_OUT": {
        "hex": "81 01 04 07 03 FF",
        "requires_ai_disabled": True,
        "description": "Zoom Wide (herauszoomen)"
    },
    "ZOOM_STOP": {
        "hex": "81 01 04 07 00 FF",
        "requires_ai_disabled": False,
        "description": "Stoppt den Zoom"
    },
}

RTSP_URL_TEMPLATE = "rtsp://{ip_address}:554/live/0"
