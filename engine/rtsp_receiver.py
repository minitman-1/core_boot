# C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot\engine\rtsp_receiver.py

import threading
import cv2
import time
import urllib.request
import urllib.error
import json
from config.network_config import network_config
from utils.logger import get_logger

log = get_logger("RtspStreamEngine")

class RtspStreamEngine:
    """
    Core-Booth Layer 1 (Engine Layer):
    Verantwortlich für den latenzfreien Empfang des RTSP-Videostreams.
    Nutzt einen Hintergrund-Thread, um Frame-Akkumulation zu verhindern.

    Ablauf:
      1. RTSP-Modus per REST-API aktivieren (PUT /ndi-rtsp/control)
      2. Echte Stream-URL von der Kamera abfragen (GET /ndi-rtsp/rtspurl)
      3. OpenCV-Capture mit dieser URL starten
    """
    def __init__(self):
        self.rtsp_url: str = ""
        self.cap = None
        self.frame = None
        self.is_running = False
        self.thread = None
        self.lock = threading.Lock()

    # ------------------------------------------------------------------
    # REST-API Hilfsmethoden
    # ------------------------------------------------------------------

    def _enable_rtsp_mode(self) -> bool:
        """Schaltet die Kamera per REST-API in den RTSP-Streaming-Modus."""
        url = f"{network_config.REST_BASE_URL}/ndi-rtsp/control"
        payload = json.dumps({"control": "rtsp"}).encode("utf-8")
        req = urllib.request.Request(
            url, data=payload,
            headers={"Content-Type": "application/json"},
            method="PUT"
        )
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                log.info(f"REST PUT /ndi-rtsp/control → HTTP {resp.status}")
                return resp.status == 200
        except urllib.error.URLError as e:
            log.error(f"REST-API nicht erreichbar: {e.reason}")
            return False

    def _fetch_rtsp_url(self) -> str:
        """Fragt die tatsächliche Stream-URL von der Kamera ab."""
        url = f"{network_config.REST_BASE_URL}/ndi-rtsp/rtspurl"
        try:
            with urllib.request.urlopen(url, timeout=5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                rtsp_url = data.get("url", "")
                log.info(f"Kamera meldet RTSP-URL: {rtsp_url}")
                return rtsp_url
        except urllib.error.URLError as e:
            log.error(f"RTSP-URL konnte nicht abgefragt werden: {e.reason}")
            return ""

    # ------------------------------------------------------------------
    # Öffentliche API
    # ------------------------------------------------------------------

    def start(self) -> bool:
        """Aktiviert RTSP, holt die URL und startet den Video-Thread."""
        log.info("Aktiviere RTSP-Modus über REST-API...")
        if not self._enable_rtsp_mode():
            log.error("RTSP-Aktivierung fehlgeschlagen. Breche ab.")
            return False

        time.sleep(1.0)  # Kamera kurz Zeit geben, den Modus umzuschalten

        self.rtsp_url = self._fetch_rtsp_url()
        if not self.rtsp_url:
            log.error("Keine gültige RTSP-URL von der Kamera erhalten.")
            return False

        log.info(f"Verbinde mit RTSP-Stream: {self.rtsp_url} ...")
        self.cap = cv2.VideoCapture(self.rtsp_url)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        if not self.cap.isOpened():
            log.error(f"RTSP-Stream konnte nicht geöffnet werden: {self.rtsp_url}")
            return False

        self.is_running = True
        self.thread = threading.Thread(target=self._update_loop, daemon=True)
        self.thread.start()
        log.info("✓ RTSP-Hintergrund-Thread erfolgreich gestartet.")
        return True

    def _update_loop(self):
        """Permanenter Lese-Loop im Hintergrund-Thread."""
        while self.is_running:
            ret, frame = self.cap.read()
            if not ret:
                log.warning("Frame-Verlust oder Verbindungsabriss.")
                time.sleep(0.1)
                continue
            with self.lock:
                self.frame = frame

    def get_latest_frame(self):
        """Gibt den aktuellsten Frame für die Inferenz/Analyse-Schicht zurück."""
        with self.lock:
            return self.frame

    def stop(self):
        """Stoppt die Video-Pipeline sauber."""
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=2.0)
        if self.cap:
            self.cap.release()
        log.info("RTSP-Stream sauber geschlossen.")