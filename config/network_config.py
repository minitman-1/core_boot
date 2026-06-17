# C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot\config\network_config.py

from pydantic_settings import BaseSettings
from pydantic import Field

class NetworkRolesConfig(BaseSettings):
    """
    Core-Booth Netzwerkkonfiguration (v0.1):
    Definiert die strikten Rollenbereiche für Internet und Kamera-WLAN.
    """
    internet_network_ssid: str = Field(default="PYUR BB6C4", description="Netzwerk für OpenAI API Zugang")
    camera_network_ssid: str = Field(default="PYUR 782C8", description="Lokales Kameranetzwerk (5 GHz)")
    
    # HIER IST DEINE ECHTE KAMERA-IP EINGETRAGEN
    OBSBOT_CAMERA_IP: str = Field(default="192.168.0.105", description="IP-Adresse der Tail Air laut OBSBOT Start App")
    OBSBOT_REST_PORT: int = Field(default=80, description="HTTP-Port der OBSBOT REST-API")

    BIND_INTERFACE_IP: str = Field(default="0.0.0.0", description="Lokales Interface zum Binden")

    @property
    def REST_BASE_URL(self) -> str:
        return f"http://{self.OBSBOT_CAMERA_IP}:{self.OBSBOT_REST_PORT}/camera/sdk"

network_config = NetworkRolesConfig()
