# Core-Booth: Architektonische Cross-Reference-Analyse

Als Grundlage für diese Analyse dienen das Implementierungsbriefing, der Deep-Research-Bericht sowie die offizielle REST-Spezifikation aus der HTML-Dokumentation des SDKs der **OBSBOT Tail Air**.

---

## 1. Machbarkeits-Matrix & Abgleich

Das offizielle SDK (RESTful API via HTTP) deckt einen Großteil deiner Anforderungen direkt ab. Die Annahme im Briefing (**A3 – Steuerung per HTTP/REST**) ist absolut valide und der Verwendung von VISCA-Hex-Bytes vorzuziehen.

### Übersicht der Anforderungen

| Anforderung aus dem Briefing | Status | Umsetzung via SDK / Protokoll |
| :--- | :--- | :--- |
| **NDI-Stream aktivieren (A2)** | 🟢 Direkt unterstützt | `PUT /ndi-rtsp/control` mit `{"control": "ndi"}` schaltet den Modus um. |
| **Ganzkörper-Tracking/Ausrichtung** | 🟢 Direkt unterstützt | `PUT /ai/workmode` mit `{"mode": "normalTrack"}` (oder `upperBody`). |
| **Verbindung prüfen / Reset (A3)** | 🟢 Direkt unterstützt | `POST /ptz/reset` setzt das Gimbal zurück. |
| **Einzelbild-Erfassung (Snapshot)** | 🟢 Direkt unterstützt | `POST /capture/trigger` löst ein Foto auf die interne SD-Karte aus. |
| **Frame Extraction (Prototyp via cv2)** | 🟡 Teilweise (Workaround) | Das SDK bietet *keine* HTTP-Schnittstelle für Live-Frames. Die Extraktion muss zwingend über den Video-Stream (NDI/RTSP) erfolgen. |

> 💡 **Wichtige Erkenntnis aus dem SDK:** Das SDK bestätigt im Pfad `/ndi-rtsp/resolution`, dass sich die Auflösungen von Aufnahme (Record), NDI/RTSP und HDMI gegenseitig beeinflussen. Für maximale Performance (bis zu 60fps) sollten alle drei auf `1080P` (`1920X1080P60`) stehen.

---

## 2. Widersprüche & Lücken (Gaps)

Bei der Detailanalyse sind kritische Abweichungen zwischen dem Deep Research und dem echten SDK aufgefallen, die zu Laufzeitfehlern führen würden:

### ⚠️ Port- und Pfad-Widerspruch (Kritisch)
* **Deep Research Vermutung:** Vermutete Pfade wie `http://<ip>/camera/sdk/ptz/reset` auf Port 80 oder Port 16284.
* **Offizielles SDK Fakt:** Die Basis-URL lautet laut Header explizit `http://192.168.88`. Das bedeutet, die Pfade lauten relativ dazu `/ptz/reset`. Ein Aufruf der Form `.../camera/sdk/ptz/reset` ist korrekt, darf aber **keinen** Port `16284` nutzen (dieser ist rein für das Desktop-Zentralprogramm reserviert).

### ⚠️ Der Modus-Ausschluss (Exklusivität)
Das SDK untermauert die Warnung aus dem Research: Ein paralleler Betrieb ist unmöglich.

```json
// GET /ndi-rtsp/control Antwortoptionen:
"control": "ndi" | "rtsp" | "off"
```

Wenn du NDI aktivierst, ist RTSP auf Hardware-Ebene deaktiviert. Dein Code in `ndi_receiver.py` darf im finalen Setup nicht auf `cv2.VideoCapture("rtsp://...")` zurückgreifen, wenn die Kamera auf `ndi` steht.

### ⚠️ Steuerung des Tracking-Ziels
Das SDK bietet unter `POST /ai/workmode/normaltrack/targetselect` die Möglichkeit, ein Ziel per normalisierten XY-Koordinaten `(0.01 bis 0.99)` auszuwählen. Da sich die Kamera physisch im Hochformat (Portrait) befindet, sind die Koordinaten im Stream gedreht. Das muss im `camera_controller.py` mathematisch transformiert werden.

---

## 3. Protokoll- & Code-Validierung

### 🏆 Protokoll-Sieg: HTTP/REST vor VISCA
Für dein Python-Projekt ist die **HTTP/REST-API das stabilste und am besten dokumentierte Protokoll**. VISCA over IP (UDP Port 52381) benötigt fehleranfälliges Enveloping von Hex-Bytes. Die REST-API liefert standardisierte HTTP-Statuscodes (`200`, `400`, `401`, `500`) und JSON-Strukturen, was die Implementierung im `error_handler.py` massiv vereinfacht.

### 📹 Validierung des Video-Transports
Für den Prototypen mit dem Zielzyklus von **30 Sekunden** ist NDI ideal (geringe Latenz). Da OpenCV (`cv2`) NDI nicht nativ ohne Kompilierungsaufwand unterstützt, ist der im Briefing erwähnte Ansatz über den *NDI Virtual Input* (der den Stream als virtuelle Webcam `0` an das OS übergibt) für Stufe 3 die stabilste Lösung.

### 🛠️ Code-Korrektur (HTTP-API Request)
Das Beispiel aus dem Research war zu generisch. Basierend auf dem echten SDK muss der Controller für den KI-Modus wie folgt aufgebaut sein:

```python
import requests

def set_camera_to_portrait_tracking(camera_ip: str):
    # Basis-URL strikt nach SDK-Vorgabe
    base_url = f"http://{camera_ip}:80/camera/sdk"
    
    # 1. NDI aktivieren
    ndi_url = f"{base_url}/ndi-rtsp/control"
    payload_ndi = {"control": "ndi"}
    
    # 2. KI auf Normal-Tracking setzen
    ai_url = f"{base_url}/ai/workmode"
    payload_ai = {"mode": "normalTrack"}
    
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    
    try:
        # Modus schalten
        response = session.put(ndi_url, json=payload_ndi, timeout=3)
        response.raise_for_status()
        
        # Tracking aktivieren
        response = session.put(ai_url, json=payload_ai, timeout=3)
        response.raise_for_status()
        
        return True
    except requests.RequestException as e:
        print(f"Kamera-Steuerungsfehler: {e}")
        return False
```

---

## 4. Konkrete Architektur-Empfehlung

Um die 30 Sekunden Zielzeit einzuhalten und ein Einfrieren der GUI (`ui/app_window.py`) während der OpenAI-Analyse (~3–8 Sekunden API-Latenz) zu verhindern, wird folgende Threading-Architektur empfohlen:

### Threading-Modell
* **Main Thread:** GUI (Tkinter/PyQt) & `state_manager.py`.
* **Worker Thread (Frame Extractor):** Ein dedizierter, leichtgewichtiger Thread liest kontinuierlich mit `cv2.VideoCapture(0)` (via NDI Virtual Input) den Stream aus, um den internen Puffer von OpenCV freizuhalten (verhindert Latenz-Stau). Bei `CAPTURE` speichert er das *aktuellste* Frame.
* **Async/Task Thread (OpenAI Connector):** Der API-Aufruf an OpenAI geschieht asynchron oder in einem separaten Thread, damit die GUI während des Zustands `ANALYZE` eine Ladeanimation anzeigen kann.

### Struktur für `camera_controller.py`
Setze die Klasse als zustandslosen Service auf, der über die IP initialisiert wird:

```python
class CameraController:
    def __init__(self, ip: str):
        self.base_url = f"http://{ip}:80/camera/sdk"
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def prepare_for_session(self) -> bool:
        """Setzt PTZ zurück und stellt sicher, dass NDI aktiv ist."""
        try:
            # PTZ Reset
            self.session.post(f"{self.base_url}/ptz/reset", timeout=3)
            # NDI Modus erzwingen
            self.session.put(f"{self.base_url}/ndi-rtsp/control", json={"control": "ndi"}, timeout=3)
            return True
        except requests.RequestException:
            return False
```
