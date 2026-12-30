# AI Tail Air Director - aktueller Implementierungsstand

Stand: 2026-06-28

## Kurzfazit

Der parallele Pfad zum urspruenglichen Clothing-Analysis-Ziel ist lauffaehig. Das Projekt hat jetzt eine FastAPI-basierte Director-Schicht mit Web-UI, Mock-Controller, Dry-Run-Schutz, echter OBSBOT-Tail-Air-Steuerung, RTSP-Frame-Quelle, OpenAI-Bildbeschreibung und Preset-Verwaltung ueber die OBSBOT-REST-API.

Die Kleidungsanalyse bleibt weiterhin ein spaeteres Ziel. Der aktuelle Stand stellt die Kamera-, Sicherheits- und Bedieninfrastruktur bereit, auf die spaeter ein OpenAI-/Vision-Director oder eine Kleidungsanalyse aufsetzen kann.

Aktuelle App-Version: `0.10.0`.

## Neue App-Schicht

Die neue Schicht liegt unter:

```text
app/
  main.py
  config.py
  models.py
  safety.py
  command_mapper.py
  ai_director.py
  vision_director.py
  frame_source.py
  obsbot_rest.py
  ptz/
    base.py
    mock.py
    dry_run.py
    obsbot_tail_air.py
    factory.py
    command_map.py
    visca_packet.py
  static/
    index.html
    styles.css
    app.js
```

Der alte Hardware-Prototyp in `main.py`, `engine/` und `analysis/` bleibt als Referenz erhalten.

## Startmodi

### Sicherer Mock-Modus

Default-Modus. Bewegt keine Kamera per VISCA.

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8014
```

Erwartung:

```text
GET /health -> backend: mock
GET /config -> dry_run: true
```

Hinweis: Auch im Mock-Modus sprechen Preset- und Frame-Funktionen mit der echten OBSBOT-REST-API, wenn die Kamera erreichbar ist.

### OBSBOT-Dry-Run

Simuliert OBSBOT-Backend, sendet aber keine VISCA-Pakete.

```powershell
$env:PTZ_BACKEND="obsbot"
$env:DRY_RUN="true"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8003
```

Erwartung:

```text
GET /health -> backend: obsbot-dry-run
```

### Live-OBSBOT

Sendet echte VISCA-over-IP-Pakete an die Kamera.

```powershell
$env:PTZ_BACKEND="obsbot"
$env:DRY_RUN="false"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8015
```

Erwartung:

```text
GET /health -> backend: obsbot
GET /config -> dry_run: false
```

## Web-UI

Die Web-UI ist unter `/` erreichbar, z.B.:

```text
http://127.0.0.1:8015/
```

Sie bietet:

- Betriebsanzeige: `SAFE PTZ`, `REST live`, oder `LIVE OBSBOT`
- Status fuer Backend, Dry-Run, Frame und Preset-REST
- PTZ-Buttons fuer Stop, Pan, Tilt und Zoom
- Director-Textfeld
- Frame-Start, Frame-Stop und Snapshot
- Preset-Liste, Preset-Speichern und Preset-Aufruf
- Activity Log

Preset-Speichern fragt vor dem Schreiben nach Bestaetigung, weil es echte Kamera-Presets ueberschreibt.

## API-Endpunkte

### Status und UI

```text
GET  /
GET  /health
GET  /config
```

### PTZ

```text
POST /ptz/move
POST /ptz/manual
POST /ptz/stop
POST /ptz/reset
POST /ptz/preset/{name}
GET  /ptz/status
POST /command
```

`/command` unterstuetzt einfache Textbefehle:

```text
left, right, up, down, zoom in, zoom out, stop, home, nullstellung
```

`/ptz/reset` ist von `home` getrennt. `home` ruft ein gespeichertes Preset auf.
`/ptz/reset` nutzt bei der OBSBOT Tail Air den REST-Endpunkt
`/camera/sdk/ptz/reset` und faehrt die echte PTZ-Reset-/Neutralposition an.
Im Mock-Modus wird diese Aktion nur simuliert.

`/ptz/manual` ist das parametrisierte manuelle Verfahren. Die UI bietet dafuer
Winkel und Geschwindigkeit an und zeigt die aktuellen Maximalwerte aus
`/config`. Der Winkel ist bei der aktuellen VISCA-Steuerung eine begrenzte
Schrittweite: intern wird daraus eine sichere Bewegungsdauer abgeleitet. Die
Geschwindigkeit bleibt ein normierter PTZ-Speed und wird je Achse durch den
Safety Layer auf `max_pan_speed`, `max_tilt_speed` oder `max_zoom_speed`
begrenzt.

### Director

```text
POST /director/command
```

Der regelbasierte Director erzeugt strukturierte Aktionen wie `ptz_move`, `ptz_stop`, `ptz_goto_preset` oder `describe_frame`. Bei einer visuellen Frage wird genau ein aktuelles JPEG an den getrennten `OpenAIVisionDirector` uebergeben. Dieser liefert eine validierte deutsche Szenenbeschreibung mit Personenanzahl, Beobachtungen, Bildausschnitt und Unsicherheiten.

Die Bildanalyse erzeugt keine PTZ-Aktion und bewegt die Kamera nicht. Ohne verfuegbares Frame antwortet der Endpoint ohne API-Aufruf mit `ok: false`.

Bei Befehlen wie `Zentriere die Person links` kann Vision zusaetzlich ein sichtbares Ziel auswaehlen und eine rein semantische Kameraausrichtung vorschlagen. Der Vorschlag verwendet nur `left/right/hold`, `up/down/hold`, `in/out/hold` und die Staerken `small/medium`. Er ist immer mit `requires_confirmation: true` markiert und wird nicht ausgefuehrt.

Die Web-UI zeigt daraus eine konkrete, begrenzte Bewegung mit `Execute` und `Discard`. Der Server speichert den Vorschlag 60 Sekunden unter einer zufaelligen ID; der Browser sendet bei der Bestaetigung keine Bewegungswerte zurueck. `Execute` ist einmalig verwendbar und fuehrt die gespeicherte Bewegung durch den Safety Layer aus. `Discard`, Ablauf oder eine wiederholte ID fuehren keine Bewegung aus.

```text
POST /director/proposals/{proposal_id}/confirm
POST /director/proposals/{proposal_id}/cancel
```

## Lokaler Follow-Modus

Der Follow-Modus verwendet OpenAI Vision genau einmal zur Zielauswahl und fuer eine normierte Zielbox. Danach verfolgt OpenCV 4.13 das Ziel lokal mit dem MIL-Tracker; laufende Frames werden nicht an OpenAI gesendet.

```text
POST /follow/start
POST /follow/stop
GET  /follow/status
```

Die lokale Regelung besitzt eine horizontale und vertikale Totzone. Ausserhalb davon entstehen kleine Pan-/Tilt-Korrekturen mit 180 ms Dauer und mindestens einer Sekunde Abstand. Jede Korrektur durchlaeuft den Safety Layer. Bei Frame-Verlust, Tracker-Fehler oder Zielverlust wird Follow beendet und PTZ gestoppt. Live-Follow verlangt `confirm_live: true`; die UI fragt dies vor dem Start nochmals ab. Der rote globale Stop beendet auch einen aktiven Follow-Modus.

Laufzeit und maximale PTZ-Korrekturen sind pro Start in der UI und im Request einstellbar. Defaults:

```json
{
  "max_duration_seconds": 30,
  "max_corrections": 0
}
```

`max_corrections: 0` bedeutet Track-only: Zielbox und Status werden aktualisiert, aber es wird keine PTZ-Korrektur ausgefuehrt. Nach Ablauf der Laufzeit oder Erreichen eines positiven Korrekturlimits stoppt Follow automatisch und sendet PTZ Stop.

Da ein MIL-Tracker nach dem Entfernen des Ziels auf Hintergrundstrukturen driften kann, wird `tracker.update(): ok` nicht allein als Zielnachweis akzeptiert. Beim Start speichert der Dienst einen lokalen HSV-Farb-/Helligkeitsfingerabdruck des Zielausschnitts. Unterschreitet die Aehnlichkeit in fuenf aufeinanderfolgenden Frames den Grenzwert, folgt `Target lost: appearance mismatch`, Follow wird beendet und PTZ gestoppt.

Die UI aktualisiert das Kamerabild waehrend Follow regelmaessig und zeichnet die normierte Zielbox samt Zielbezeichnung darueber. Bei Zielverlust verschwindet die Box. Der Status zeigt Frames, Laufzeit, Korrekturen und den aktuellen Match-Prozentwert.

Konfiguration:

```text
OPENAI_API_KEY  vorhandener Umgebungs-Schluessel
OPENAI_MODEL    Default: gpt-4.1-mini
VISION_DETAIL   Default: low
```

### Frame Source

```text
POST /frame/start
POST /frame/stop
GET  /frame/status
GET  /frame/snapshot
```

Getesteter RTSP-Pfad:

```text
rtsp://192.168.0.105/stream1
```

### Presets

```text
GET  /presets
POST /presets/{preset_id}/set
POST /presets/{preset_id}/call
```

Die Kamera liefert Presets per REST mit dem Feld `presetList`. Namen sind Base64-kodiert. Beispiel:

```json
{
  "id": 0,
  "name": "SG9tZQ==",
  "pitch": -0.03,
  "yaw": 0,
  "roll": 0,
  "ratio": 1
}
```

Der Client dekodiert daraus `Home`.

## OBSBOT-Kommunikation

### VISCA-over-IP

Konfiguration:

```text
OBSBOT host: 192.168.0.105
VISCA port: 52381
Transport: UDP
Packet format: encapsulated_visca
```

Implementiert:

- AI tracking off
- Pan left/right
- Tilt up/down
- diagonale Pan/Tilt-Bewegungen
- PTZ stop
- Zoom in/out
- Zoom stop

`stop()` sendet sowohl `PTZ_STOP` als auch `ZOOM_STOP`.

### OBSBOT REST

Konfiguration:

```text
REST base: http://192.168.0.105:80/camera/sdk
```

Verwendet fuer:

- RTSP-Modus aktivieren
- RTSP-URL abrufen
- Presets lesen
- Presets setzen
- Presets aufrufen
- PTZ-Reset/Nullstellung

## Sicherheitslogik

Der Safety Layer begrenzt:

- Pan-Speed
- Tilt-Speed
- Zoom-Speed
- Bewegungsdauer
- erlaubte Preset-Namen
- Emergency-Stop-Status

Standardwerte:

```text
max_pan_speed: 0.4
max_tilt_speed: 0.3
max_zoom_speed: 0.2
min_duration_ms: 50
max_duration_ms: 1000
max_manual_angle_degrees: 15
```

Wichtig:

- `PTZ_BACKEND=obsbot` allein reicht nicht fuer echte VISCA-Bewegung.
- Erst `PTZ_BACKEND=obsbot` und `DRY_RUN=false` schaltet Live-PTZ scharf.
- Preset-REST kann auch im Mock-Modus echte Kamera-Presets schreiben.

## Getesteter Stand

Ausgefuehrt:

```text
61 passed, 1 warning
```

Manuell validiert:

- Mock-UI
- OBSBOT-Dry-Run
- Live-OBSBOT-UI
- Stop
- Pan links/rechts
- Tilt hoch/runter
- Auto-Stop
- RTSP-Start
- Snapshot
- Preset Save
- Preset Load
- Preset-Liste mit Home, P2, P3
- echter OpenAI-Vision-Aufruf mit gespeichertem OBSBOT-Snapshot
- strukturierte deutsche Szenenbeschreibung ohne PTZ-Bewegung
- Zielauswahl und Kameraempfehlung ohne automatische Ausfuehrung
- kurzlebiger, einmaliger Bestaetigungs-Workflow
- Verwerfen ohne Kamerabewegung
- Vision-Zielbox fuer lokale Tracker-Initialisierung
- lokaler OpenCV-MIL-Follow-Modus mit Totzone und Korrekturintervall
- explizite Live-Freigabe und Stop bei Zielverlust
- konfigurierbare automatische Abschaltung und Korrekturgrenze
- sichere Defaults: 30 Sekunden und null PTZ-Korrekturen
- lokale Erscheinungspruefung gegen Tracker-Drift
- sichtbare Zielbox und Match-Wert in der Web-UI
- echte PTZ-Nullstellung ueber `/ptz/reset`
- parametrisches manuelles PTZ-Verfahren ueber `/ptz/manual`
- UI-Anzeige fuer Winkel, Geschwindigkeit und Maximalwerte

## Dokumentationspaket

Der aktuelle Stand ist in drei ergaenzenden Dokumenten festgehalten:

- `CHANGELOG.md` fuer den chronologischen Verlauf.
- `docs/adr/0001-ai-tail-air-director-parallelpfad.md` fuer die zentrale
  Architekturentscheidung, den AI Tail Air Director als sicheren Parallelpfad
  zur spaeteren Kleidungsanalyse aufzubauen.
- `docs/03_Technische_Systemdokumentation/01_Architektur_Design/ai_tail_air_director_umsetzungsbericht.md` als lesbarer
  Umsetzungsbericht mit Bausteinen, Tests, offenem Stand und naechsten
  Schritten.

## Offene naechste Schritte

1. Follow-Modus im Mock-Betrieb mit bewegter Person validieren.
2. Danach gedrosselten Live-Follow hardwareseitig validieren.
3. Kleidungsanalyse als eigener Analysepfad auf derselben Frame Source.
4. Prozess-/Port-Management aufraeumen, damit nicht viele alte Uvicorn-Instanzen parallel laufen.
