# C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot\utils\network_checker.py

import subprocess
import platform
from config.network_config import network_config

def ping_camera() -> bool:
    """
    Prüft, ob die OBSBOT Tail Air unter der konfigurierten IP erreichbar ist.
    Gibt True zurück, wenn die Kamera antwortet, andernfalls False.
    """
    ip = network_config.OBSBOT_CAMERA_IP
    
    # Parameter für den Ping-Befehl je nach Betriebssystem
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', ip]
    
    print(f"[Network Check] Sende Prüf-Signal (Ping) an OBSBOT Tail Air ({ip})...")
    
    try:
        # Unter Windows erzwingen wir 'cp850', um den UnicodeDecodeError bei Umlauten zu verhindern
        encoding_setting = 'cp850' if platform.system().lower() == 'windows' else 'utf-8'
        
        result = subprocess.run(
            command, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            encoding=encoding_setting,  # Explizite, sichere Codierung
            timeout=3.0
        )
        
        if result.returncode == 0:
            print(f"[Network Check] ✓ Kamera ERREICHBAR im Netzwerk '{network_config.camera_network_ssid}'.")
            return True
        else:
            print(f"[Network Check] ✗ Kamera NICHT erreichbar. Prüfe Kabel oder ob die Kamera an ist.")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"[Network Check] ✗ Zeitüberschreitung (Timeout) beim Ping-Versuch.")
        return False
    except Exception as e:
        print(f"[Network Check] Systemfehler bei der Netzwerkprüfung: {str(e)}")
        return False
