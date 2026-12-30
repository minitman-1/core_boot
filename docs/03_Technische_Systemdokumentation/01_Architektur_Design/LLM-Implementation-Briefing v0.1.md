# LLM-Implementation-Briefing v0.1
**Projekt:** Core-Booth – KI-gestützte Sensor-KI-Plattform mit austauschbarer Ausgabe
**Datum:** 15. Juni 2026
**ID:** ID031

---

## 1. Ziel des Implementierungsauftrags
Implementierung eines Python-Prototypen für "Core-Booth" (KI-gestützter Fotoautomat / Sensor-KI-Plattform). 
- **Ablauf:** Person wird per OBSBOT Tail Air im Hochformat erfasst (Ganzkörper). Ein Einzelbild wird an die multimodale OpenAI-Analysepipeline übergeben. Das Ergebnis wird als strukturiertes `Analysis Object` erzeugt und über einen austauschbaren Presentation Layer dargestellt.
- **Zielzyklus:** Ein kompletter Durchlauf soll ca. 30 Sekunden dauern.

---

## 2. Technischer Kontext & Hardware
- **Kamera:** OBSBOT Tail Air
- **Bildübertragung:** NDI / NDI HX
- **Host-Laptop:** Intel Core i7-8850H (6 Kerne / 12 Threads), 16 GB RAM
- **Netzwerk:** Lokaler PYUR/Compal-Router
- **Ausgabe:** Zunächst Monitor, später optional Wireless Display, AR/XR-Brille oder Smart Glasses.

### Geometrie & Setup
- **Aufnahme:** Ganzkörperaufnahme, frontal
- **Kamera-Ausrichtung:** Physisch im Hochformat (Portrait) gedreht auf Stativ
- **Kamerahöhe:** ca. 1,6 m
- **Abstand Person–Kamera:** 1,5 – 2,5 m

---

## 3. Kern-Architekturentscheidungen (Leitplanken)
- **A1 – Kamera:** OBSBOT Tail Air ist die primäre Bildquelle.
- **A2 – Bildübertragung:** Videostream wird per NDI/NDI HX zum Laptop übertragen.
- **A3 – Steuerung:** Die Kamera wird soweit möglich per HTTP/REST gesteuert.
- **A4 – Rechnerrolle:** Der Laptop agiert als Steuereinheit, Gateway, Frame-Extractor, API-Client und Presentation Host.
- **A5 – KI-Schicht:** Multimodale Analyse über OpenAI API mit Prompt-Prinzip `clothing_analysator_v1`.
- **A6 – Ausgabe:** Strikt entkoppelter Presentation Layer. Keine feste Bindung an ein Anzeigegerät!

> ⚠️ **WICHTIGE LEITPLANKE:** Keine direkte Kopplung zwischen OpenAI-Antwort und Monitor! Es gilt immer die Kette: 
> `OpenAI Antwort` -> `Analysis Object` -> `Renderer` -> `Presentation Device`.

---

## 4. Gewünschte Python-Projektstruktur
```text
core_booth/
├── main.py              # Startpunkt, Konfiguration laden, Hauptloop
├── config.py            # Kamera-IP, NDI-Quelle, OpenAI-Modell, Timeouts
├── state_manager.py     # Zustandsautomat (Zustände siehe unten)
├── input_manager.py     # Trigger-Verarbeitung (Laptop-Taste / Sprache) -> START_EVENT
├── camera_controller.py # Steuerung der Tail Air über REST (Verbindung, Presets, Reset)
├── ndi_receiver.py      # Empfängt Videostream (Prototyp: NDI Virtual Input via cv2.VideoCapture(0))
├── frame_extractor.py   # Extrahiert Frame, prüft Rotation, speichert JPEG
├── openai_connector.py  # Bild + Prompt an OpenAI, extrahiert JSON
├── analysis_object.py   # Definiert das zentrale neutrale Analyseobjekt-Schema
├── error_handler.py     # Fehlerklassen (NDI, Kamera, API Timeout, ungültiges JSON)
├── logger.py            # Protokollierung (Session-ID, Startzeit, API-Latenz, Fehler)
├── renderers/           # Presentation Layer
│   ├── __init__.py
│   ├── base_renderer.py # Gemeinsames Renderer-Interface
│   ├── monitor_renderer.py            # Ausführlich, große Schrift, klare Struktur
│   ├── wireless_display_renderer.py   # Reduziert, robuste Darstellung
│   └── smart_glasses_renderer.py      # Kurztext für Brillen (3-5 Zeilen max)
├── ui/
│   ├── __init__.py
│   └── app_window.py    # GUI Mindestzustände: Bereit, Countdown, Analyse, Ergebnis, Fehler
└── tests/               # Unit-Tests für StateManager, AnalysisObject, Renderers
```

---

## 5. Daten-Schema: Analysis Object
Das zentrale, geräteunabhängige JSON-Schema in `analysis_object.py`:

```json
{
  "session_id": "",
  "timestamp": "",
  "input_image": {
    "filename": "",
    "orientation": "portrait",
    "view": "full_body"
  },
  "person_visibility": {
    "full_body_visible": true,
    "head_visible": true,
    "feet_visible": true,
    "occlusions": []
  },
  "clothing_analysis": {
    "upper_body": [],
    "lower_body": [],
    "footwear": [],
    "accessories": [],
    "colors": [],
    "patterns": [],
    "style_impression": "",
    "occasion_impression": ""
  },
  "uncertainties": [],
  "rendering_hints": {
    "short_summary": "",
    "display_priority": []
  }
}
```

---

## 6. Zustandsautomat (StateManager)
Das System steuert den Ablauf sequentiell über folgende Zustände:

`INIT` -> `READY` -> (START_EVENT via Trigger) -> `COUNTDOWN` -> `CAPTURE` -> `ANALYZE` -> `DISPLAY` -> (Timer ~10s) -> `RESET` -> `READY`.
*Fehlerübergang:* Jeder Zustand -> `ERROR` -> Recovery oder `RESET`.

---

## 7. Schnittstellen-Matrix

| ID | Quelle | Ziel | Protokoll | Daten | Frequenz |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **IF_001** | Tail Air | Laptop | NDI / NDI HX | Video | kontinuierlich |
| **IF_002** | Laptop | Tail Air | HTTP REST | Steuerbefehle | ereignisbasiert |
| **IF_003** | Laptop | OpenAI API | HTTPS | Bild + Prompt | pro Analyse |
| **IF_004** | OpenAI API | Laptop | HTTPS | Analysis Object (JSON) | pro Analyse |
| **IF_005** | Laptop | Presentation Dev | GUI/Display/Web | Analyseanzeige | pro Analyse |

---

## 8. Implementierungsstufen & Akzeptanzkriterien
1. **Stufe 1 – Projektgerüst:** Ordnerstruktur & StateManager-Simulation.
2. **Stufe 2 – UI und Renderer:** `MonitorRenderer` und `AppWindow` mit Dummy-Daten.
3. **Stufe 3 – Frame Extraction:** Stream über OpenCV erfassen (Hochformat beachten).
4. **Stufe 4 – OpenAI Connector:** API-Anbindung, JSON-Extraktion & Validierung.
5. **Stufe 5 – Integration:** End-to-End Workflow-Test.
6. **Stufe 6 – Fehlerbehandlung:** Timeouts, API-Fehler, ungültiges JSON abfangen.
