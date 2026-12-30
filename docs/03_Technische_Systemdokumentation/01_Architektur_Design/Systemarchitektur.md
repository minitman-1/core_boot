# Systemarchitektur

## Überblick

`app.main:create_app` setzt die Anwendung aus einer HTTP-Schicht, der Safety-Schicht, austauschbaren PTZ-Controllern, Frame-Erfassung, Vision-Auswertung, Proposal-Speicher und lokalem Follow-Service zusammen.

```text
Web-UI / HTTP-Client
        |
     FastAPI
  /     |      \
PTZ  Frames   Director/Follow
 |      |          |
Safety  RTSP   Vision -> Proposal Store
 |                 |
PTZ-Backend <---- Bestätigung
```

## Komponenten

| Komponente | Verantwortung |
|---|---|
| `app/main.py` | Endpunkte, Abhängigkeitsverdrahtung, Fehlerübersetzung in HTTP-Antworten |
| `app/models.py` | Pydantic-Modelle für Anfragen, Status und Antworten |
| `app/safety.py` | Begrenzung von Bewegung, Notstopp und Preset-Validierung |
| `app/ptz/` | Abstraktes PTZ-Interface sowie Mock-, Dry-Run- und OBSBOT/VISCA-Implementierung |
| `app/frame_source.py` | RTSP-Aktivierung, Frame-Thread, Snapshot-Encoding |
| `app/obsbot_rest.py` | REST-Aufrufe für RTSP, Presets und Reset |
| `app/vision_director.py` | Strukturierte Szenenbeschreibung über OpenAI Responses API |
| `app/proposal_store.py` | Kurzlebige, einmalig konsumierbare Kameravorschläge |
| `app/follow_service.py` | Lokales Tracking und begrenzte PTZ-Korrekturen |
| `app/static/` | HTML, CSS und JavaScript der Web-Oberfläche |

## Bewegungsfluss

1. Ein Client sendet eine PTZ-Anfrage, ein Textkommando oder bestätigt einen Vorschlag.
2. Die Anwendung erzeugt ein `PTZMoveRequest` oder liest ein erlaubtes Preset.
3. `SafetyLayer` prüft den Notstopp und begrenzt die Werte auf die Konfiguration.
4. Der gewählte Controller führt im Mock-, Dry-Run- oder OBSBOT-Modus aus.
5. Die Antwort enthält den aktuellen `PTZStatus`.

## Vision- und Follow-Fluss

Eine visuelle Anfrage benötigt einen JPEG-Frame. Der Vision-Director liefert eine strukturierte `SceneDescription`; eine optionale `CameraSuggestion` wird als einmaliger Proposal gespeichert. Erst die Bestätigung löst eine Bewegung durch die Safety-Schicht aus.

Beim Follow-Modus initialisiert die Vision-Auswertung genau einmal eine normalisierte Zielbox. Anschließend arbeitet ein lokaler OpenCV-MIL-Tracker. Der Service stoppt sich bei Zeit- oder Korrekturlimit, Frame-Verlust, Trackerfehler oder wiederholtem Erscheinungs-Mismatch.

## Sicherheitsgrenzen

Die Standardwerte sind `mock` und `dry_run=true`. Ein OBSBOT-Controller wird nur bei `PTZ_BACKEND=obsbot` instanziiert; bei weiter aktivem Dry-Run werden keine VISCA-Pakete gesendet. Die Konfiguration begrenzt standardmäßig Pan auf 0,4, Tilt auf 0,3, Zoom auf 0,2 und Bewegungen auf 50 bis 1.000 ms.
