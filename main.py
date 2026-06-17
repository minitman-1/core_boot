# C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot\main.py

import sys
import time
import cv2
from config.network_config import network_config
from utils.network_checker import ping_camera
from analysis.command_validator import ViscaAnalysisObject
from engine.udp_sender import ViscaUdpEngine
from engine.rtsp_receiver import RtspStreamEngine

def run_core_booth_full_system():
    print("==================================================")
    print("   CORE-BOOTH (v0.1) - MULTI-ENGINE INTEGRATION   ")
    print("==================================================")
    
    # 1. Netzwerk prüfen
    if not ping_camera():
        print("[CRITICAL ERROR] Kamera nicht erreichbar.")
        sys.exit(1)
        
    # 2. Engines initialisieren
    visca_engine = ViscaUdpEngine(camera_ip=network_config.OBSBOT_CAMERA_IP)
    video_engine = RtspStreamEngine()
    
    if not video_engine.start():
        visca_engine.close()
        sys.exit(1)
        
    ai_tracking_status = True
    
    try:
        # KI-Tracking direkt zu Beginn abschalten
        print("\n[System] Deaktiviere KI-Tracking für manuelle Kontrolle...")
        off_cmd = ViscaAnalysisObject.analyze("AI_TRACKING_OFF", ai_tracking_active=ai_tracking_status)
        if visca_engine.send_validated_command(off_cmd):
            ai_tracking_status = False
            
        time.sleep(1.0)
        
        # Trigger für den Schwenk setzen
        print("\n[System] Starte Schwenk-Manöver...")
        pan_cmd = ViscaAnalysisObject.analyze("PAN_RIGHT", ai_tracking_active=ai_tracking_status)
        visca_engine.send_validated_command(pan_cmd)
        
        start_time = time.time()
        stop_sent = False
        
        print("\n--> Drücke 'q' im Videofenster, um das System vorzeitig zu beenden.")
        
        # --- HAUPT-ANZEIGE-LOOP (Simuliert Presentation Layer) ---
        while True:
            frame = video_engine.get_latest_frame()
            
            if frame is not None:
                # Live-Bild im Windows-Fenster anzeigen
                cv2.imshow("Core-Booth Live Feed (RTSP)", frame)
                
            # Nach genau 2.5 Sekunden Schwenk stoppen
            if not stop_sent and (time.time() - start_time) > 2.5:
                print("\n[System] 2.5 Sekunden um. Sende Stop-Befehl...")
                stop_cmd = ViscaAnalysisObject.analyze("PTZ_STOP", ai_tracking_active=ai_tracking_status)
                visca_engine.send_validated_command(stop_cmd)
                stop_sent = True
                
            # Abbrechen mit Taste 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    finally:
        # Alles sauber herunterfahren
        print("\n[System] Fahre Sockets und Video-Pipelines herunter...")
        visca_engine.close()
        video_engine.stop()
        cv2.destroyAllWindows()
        print("==================================================")

if __name__ == "__main__":
    run_core_booth_full_system()
