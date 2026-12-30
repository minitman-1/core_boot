# Betrieb und Konfiguration

## Voraussetzungen

- Python ab 3.10 laut Projektmetadaten
- Abhängigkeiten aus `requirements.txt`
- Für Kamerabetrieb: erreichbare OBSBOT Tail Air im vorgesehenen Netz
- Für Vision-Funktionen: `OPENAI_API_KEY` als echte Umgebungsvariable

## Lokaler Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8014
```

Danach ist die Oberfläche unter `http://127.0.0.1:8014/` erreichbar. Der sichere Startmodus ist Mock-PTZ.

## Konfiguration

`AppConfig` liest Umgebungsvariablen ohne Präfix. Eine `.env`-Datei wird derzeit nicht automatisch geladen. Die Datei `.env.example` dokumentiert die Variablennamen ohne geheime Werte.

| Variable | Standard | Bedeutung |
|---|---:|---|
| `PTZ_BACKEND` | `mock` | `mock` oder `obsbot` |
| `DRY_RUN` | `true` | Verhindert reale Bewegung im OBSBOT-Pfad |
| `OBSBOT_HOST` | kamerainterner Standard | Kameraadresse |
| `OBSBOT_PORT` | `52381` | VISCA-over-IP UDP-Port |
| `OBSBOT_REST_PORT` | `80` | OBSBOT-REST-Port |
| `OPENAI_MODEL` | `gpt-4.1-mini` | Modell für strukturierte Vision |
| `VISION_DETAIL` | `low` | Bilddetail für Vision |
| `MAX_PAN_SPEED` | `0.4` | maximale Pan-Komponente |
| `MAX_TILT_SPEED` | `0.3` | maximale Tilt-Komponente |
| `MAX_ZOOM_SPEED` | `0.2` | maximale Zoom-Komponente |

## Betriebsmodi

| Modus | Wirkung |
|---|---|
| Mock | Rein lokaler Status; keine Kamera oder Netzwerkverbindung erforderlich. |
| OBSBOT + Dry-Run | OBSBOT-Konfiguration wird abgebildet, Bewegungen werden nicht gesendet. |
| OBSBOT live | VISCA über UDP und REST-Aufrufe zur Kamera; nur bewusst mit `DRY_RUN=false` betreiben. |

## Laufzeitdaten und Protokolle

Neue Logs, Captures, Aufzeichnungen und Snapshots gehören unter `data/runtime/`. Der historische Bestand in `logs/` und `snapshots/` wird nicht automatisch umgezogen. Agenten-Metriken werden append-only in `metrics/messungen.jsonl` geführt und mit den Projektwerkzeugen geprüft.

## Sicherheitscheck vor Live-Betrieb

1. `PTZ_BACKEND=obsbot` und `DRY_RUN=false` bewusst prüfen.
2. Netzwerkadresse, Port und Kameraantwort kontrollieren.
3. Bewegungsgrenzen klein halten.
4. Zuerst Stop und Reset testen.
5. Follow nur mit ausdrücklicher Live-Bestätigung und kleinem Zeit-/Korrekturlimit starten.
