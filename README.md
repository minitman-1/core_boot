# core_boot

Kamera-, Sicherheits- und Bedieninfrastruktur für die Kleidungsanalyse: Der AI Tail Air Director steuert eine OBSBOT Tail Air (PTZ, Presets, Follow, RTSP-Frames) über eine FastAPI-App mit Web-UI. Bewegungen laufen immer über einen Safety Layer; Standard ist `mock` mit `dry_run`, also ohne Hardwarebewegung (siehe `docs/adr/0001-ai-tail-air-director-parallelpfad.md`).

| | |
|---|---|
| Kürzel (Messung) | `CBOT` |
| Agenten | Codex |
| Angelegt mit | agent_stack `create_structure_v10.ps1` |

## Einstieg

| Wofür | Datei |
|---|---|
| Regeln für Agenten (einzige Regelquelle) | [AGENTS.md](AGENTS.md) |
| Zweck je Ordner und Verzeichnisbaum | [STRUKTUR.md](STRUKTUR.md) |
| Dokumentation (Ebenen `01_` bis `05_`) | [docs/README.md](docs/README.md) |
| Änderungen | [CHANGELOG.md](CHANGELOG.md) |
| Messung von Agentenläufen | [Messmethodik_v2.md](Messmethodik_v2.md) |

## Schnellstart

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Start der App (UI unter http://127.0.0.1:8014/) und Tests:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8014
.\.venv\Scripts\python.exe -m pytest
```

Einstellungen (Kamera-Adresse, Backend, OpenAI-Modell) kommen aus Umgebungsvariablen; Namen und Vorgaben stehen in `.env.example`. Hinweis: `app/config.py` liest eine `.env` derzeit nicht von selbst ein (kein `env_file`). Live-Hardware nur mit `PTZ_BACKEND=obsbot` und bewusst `DRY_RUN=false`.

`main.py` im Root ist der ältere Core-Booth-Prototyp (VISCA/UDP + RTSP direkt).

## Pflege

Diese Datei gehört dem Projekt: Das Strukturskript legt sie nur an, wenn sie fehlt, und überschreibt sie nie, auch nicht mit `-Force`. Ausführliche Inhalte gehören nach `docs/`, hier nur Zweck, Einstieg und Schnellstart.