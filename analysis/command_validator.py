# C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot\analysis\command_validator.py

from pydantic import BaseModel, Field, field_validator
import re
from config.obsbot_specs import VISCA_MATRIX

class ViscaAnalysisObject(BaseModel):
    """
    Core-Booth Layer 2 (Analysis Object):
    Kapselt, bereinigt und validiert einen VISCA-Befehl vor der Injektion.
    """
    command_key: str = Field(..., description="Der Bezeichner aus der VISCA_MATRIX, z.B. 'PAN_LEFT'")
    hex_payload: str = Field(..., description="Der bereinigte Hex-String des Befehls")
    is_executable: bool = Field(..., description="Flag, ob der Befehl im aktuellen Kamerazustand ausgeführt werden darf")
    reason: str = Field(default="Validiert", description="Begründung für den Ausführungsstatus")

    @classmethod
    def analyze(cls, command_key: str, ai_tracking_active: bool) -> "ViscaAnalysisObject":
        """
        Analysiert einen Befehl anhand des aktuellen Systemzustands (KI-Tracking-Status).
        Dies trennt die Logik strikt von der Hardware-Ausführung.
        """
        # 1. Prüfen, ob der Befehl überhaupt in der Konfiguration existiert
        if command_key not in VISCA_MATRIX:
            return cls(
                command_key=command_key,
                hex_payload="",
                is_executable=False,
                reason=f"Kritischer Fehler: Befehl '{command_key}' existiert nicht in obsbot_specs.py"
            )
        
        spec = VISCA_MATRIX[command_key]
        raw_hex = spec["hex"]
        requires_ai_disabled = spec["requires_ai_disabled"]
        
        # 2. Syntax-Bereinigung und Validierung (VISCA-Rahmen)
        clean_hex = re.sub(r'\s+', '', raw_hex).upper()
        
        if not clean_hex.startswith("81") or not clean_hex.endswith("FF"):
            return cls(
                command_key=command_key,
                hex_payload=clean_hex,
                is_executable=False,
                reason="Syntax-Fehler: VISCA-Paket muss mit '81' beginnen und 'FF' enden."
            )
            
        if len(clean_hex) % 2 != 0:
            return cls(
                command_key=command_key,
                hex_payload=clean_hex,
                is_executable=False,
                reason="Syntax-Fehler: Ungerade Anzahl an Hex-Zeichen."
            )

        # 3. Interdependenz-Prüfung (Der Kardinalfehler des AI-Trackings)
        if requires_ai_disabled and ai_tracking_active:
            return cls(
                command_key=command_key,
                hex_payload=clean_hex,
                is_executable=False,
                reason=f"Blockiert: '{command_key}' erfordert deaktiviertes KI-Tracking. Aktueller Status: AKTIV."
            )
            
        # Wenn alle Prüfungen bestanden sind
        return cls(
            command_key=command_key,
            hex_payload=clean_hex,
            is_executable=True,
            reason="Freigegeben für Hardware-Injektion."
        )
