# Bericht: AI Tail Air Director

**Projektidee:** Ein multimodaler AI-Agent soll den Laptop-Bildschirm oder den Videostream einer OBSBOT Tail Air sehen, Nutzerbefehle verstehen und die PTZ-Kamera sicher navigieren.  
**Stand:** 18. Juni 2026  
**Zielgruppe:** Technische Diskussion, Architekturentscheidung und Codex-/Coding-Agent-Briefing

---

## 1. Kurzfazit

Das Vorhaben ist realisierbar, sollte aber nicht als monolithisches "KI-Modell steuert direkt die Kamera" umgesetzt werden. Empfehlenswert ist ein **Agenten-System** aus getrennten Bausteinen:

```text
Videoquelle / Screen Capture
        ↓
Frame-Auswahl und optionale lokale Computer Vision
        ↓
OpenAI Vision / Realtime Agent
        ↓
strukturierte Tool Calls
        ↓
Safety Layer
        ↓
OBSBOT Tail Air VISCA-over-IP Controller
        ↓
PTZ-Kamera
```

Für die **OBSBOT Tail Air** sollte der MVP nicht auf ONVIF basieren. Die offizielle OBSBOT-VISCA-Dokumentation beschreibt, dass die **Tail Air VISCA over IP unterstützt**, während Tail 2 zusätzlich VISCA over UART unterstützt. Für die Tail Air ist daher **VISCA over IP** der primäre Steuerpfad.

Die beste MVP-Reihenfolge ist:

1. **Mock-PTZ-Controller** ohne echte Kamera
2. **VISCA-over-IP-Steuerung** der OBSBOT Tail Air
3. **Frame-Analyse** aus RTSP, NDI, UVC, OBS oder Screenshot
4. **AI Camera Director** mit strukturierten Tool Calls
5. Optional: **Voice/Realtimemodus**
6. Optional: **Follow Mode** mit lokalem Tracking oder OBSBOT-eigenem Tracking

---

## 2. Ausgangslage und Annahmen

### Hardware

Die Zielkamera ist eine **OBSBOT Tail Air**, eine kompakte 4K-PTZ-Streaming-Kamera mit AI-Tracking-Funktionen. OBSBOT beschreibt die Tail Air als 4K-PTZ-Kamera mit Human-, Animal- und Object-Tracking sowie verschiedenen Streaming-/Produktionsszenarien.

### Steuerung

Nach aktueller Quellenlage ist **ONVIF nicht der richtige Primärpfad** für dieses Gerät. Stattdessen sollte die Steuerung über **VISCA over IP** erfolgen.

Wichtige Konsequenz:

```text
Nicht:
AI Agent → ONVIF Controller → OBSBOT Tail Air

Sondern:
AI Agent → Safety Layer → VISCA-over-IP Controller → OBSBOT Tail Air
```

### Video

Der Videopfad ist getrennt vom Steuerpfad. Je nach Setup kann der Agent Frames aus einer der folgenden Quellen erhalten:

- RTSP-Stream
- NDI-Stream, falls verfügbar bzw. lizenziert/aktiviert
- UVC/USB-Webcam-Signal
- OBS-Quelle oder OBS-Snapshot
- periodische Laptop-Screenshots

---

## 3. Zielbild

Das System soll nicht jedes Videoframe durch ein großes Sprachmodell schicken. Das wäre teuer, langsam und unruhig in der Steuerung. Besser ist eine Trennung zwischen **semantischer Entscheidung** und **schneller Regelung**.

### Empfohlenes Muster

```text
User sagt: "Zoome auf die Person links."
        ↓
AI Director analysiert ein aktuelles Frame.
        ↓
AI Director gibt Tool Call aus:
  ptz_move / ptz_goto_preset / set_tracking_target / ptz_stop
        ↓
Safety Layer begrenzt Geschwindigkeit, Zoom und Dauer.
        ↓
VISCA Controller sendet Kamera-Befehl.
        ↓
Neues Frame wird geprüft.
```

### Für Follow Mode

```text
User sagt: "Folge dem Sprecher."
        ↓
AI Director wählt Zielperson oder Zielregion.
        ↓
Lokaler Tracker hält das Ziel mittig.
        ↓
GPT/Vision wird nur bei Zielverlust, Unsicherheit oder neuem Nutzerbefehl erneut gefragt.
```

Dieses Hybridmodell ist robuster als ein reines GPT-Regelungssystem.

---

## 4. Architekturvarianten

### Variante A: Screen Observer

**Beschreibung:** Der Agent sieht periodisch Laptop-Screenshots und beschreibt oder bewertet, was auf dem Bildschirm passiert.

**Vorteile**

- Geringster technischer Aufwand
- Kein Kamerarisiko
- Gut für eine erste Vision-Demo

**Nachteile**

- Kein PTZ-Gimmick
- Datenschutz muss sauber gelöst werden
- Gefahr, sensible Bildschirminhalte zu verarbeiten

**Eignung:** Gute Vorstufe, aber nicht der stärkste Demo-Effekt.

---

### Variante B: VISCA Preset Controller

**Beschreibung:** Der Nutzer gibt Befehle wie "Home", "Tür", "Whiteboard", "Totale". Das System fährt feste Presets an.

**Vorteile**

- Sehr stabil
- Schnell testbar
- Geringes Risiko
- Ideal als erster Kameratest

**Nachteile**

- Weniger "intelligent"
- Presets müssen manuell definiert werden

**Eignung:** Sehr guter erster MVP.

---

### Variante C: AI Camera Director

**Beschreibung:** Das Modell sieht ein aktuelles Frame und entscheidet semantisch, ob ein Preset, eine kleine Bewegung oder ein Zoom sinnvoll ist.

**Beispiele**

- "Zeig die Person links."
- "Such das Whiteboard."
- "Richte die Kamera auf die Tür."
- "Was siehst du gerade?"
- "Zoom leicht auf den Sprecher."

**Vorteile**

- Starker Gimmick-Faktor
- Gute Balance aus Machbarkeit und Wow-Effekt
- Klare Tool-Call-Struktur möglich

**Nachteile**

- Braucht robuste Safety-Schicht
- Latenz und Kosten hängen von Frame-Intervall und Modellwahl ab
- Modell kann sich in komplexen Szenen irren

**Eignung:** Beste Zielvariante für den ersten AI-Prototyp.

---

### Variante D: Autonomous Follow Cam

**Beschreibung:** Das Modell wählt ein Ziel; lokale Computer Vision oder OBSBOT-eigenes Tracking hält es im Bild.

**Vorteile**

- Höchster Demo-Wert
- Praktisch nutzbar für Sprecher, Meetings, Bühne, Whiteboard
- AI muss nicht jeden Frame entscheiden

**Nachteile**

- Höhere Komplexität
- Zielverlust, Okklusionen und wechselnde Lichtverhältnisse müssen behandelt werden
- Muss klar durch Nutzer aktiviert und stoppbar sein

**Eignung:** Gute zweite Ausbaustufe nach stabiler VISCA-Steuerung.

---

## 5. Empfohlene Entscheidung

Empfohlen wird ein schrittweiser Aufbau:

```text
Milestone 1: MockPTZ + REST API
Milestone 2: OBSBOT Tail Air VISCA-over-IP Controller
Milestone 3: Frame Capture aus OBS/RTSP/NDI/UVC
Milestone 4: AI Camera Director mit Vision und Tool Calls
Milestone 5: Voice/Realtimemodus
Milestone 6: Follow Mode
```

Die wichtigste technische Empfehlung lautet:

> Erst die Kamera zuverlässig per VISCA steuern, dann AI/Vision hinzufügen.

Der Grund: Wenn `left`, `right`, `up`, `down`, `zoom in`, `zoom out`, `stop` und `preset` stabil funktionieren, ist der AI-Anteil danach vergleichsweise gut isolierbar.

---

## 6. Technische Zielarchitektur

### Komponenten

```text
app/
  main.py
  config.py
  safety.py
  ai_director.py
  frame_source.py
  ptz/
    base.py
    mock.py
    obsbot_tail_air_visca.py
    visca_packet.py
    command_map.py
  tests/
```

### Laufzeitfluss

```text
User Command
    ↓
/command Endpoint
    ↓
AI Director oder Simple Command Mapper
    ↓
strukturierter Befehl:
  ptz_move | ptz_stop | ptz_goto_preset | set_tracking_target
    ↓
Safety Layer
    ↓
MockPTZ oder ObsbotTailAirViscaController
    ↓
Kamera
```

---

## 7. AI-Bausteine

### Responses API

Die OpenAI Responses API eignet sich für:

- Analyse einzelner Bilder oder Screenshots
- strukturierte JSON-Ausgaben
- Function Calling bzw. Tool Calls
- Entscheidungslogik wie "welcher Kamerabefehl ist sinnvoll?"

Beispielhafter Modell-Output:

```json
{
  "action": "ptz_move",
  "pan": -0.2,
  "tilt": 0.0,
  "zoom": 0.1,
  "duration_ms": 300,
  "reason": "Die gewünschte Person befindet sich leicht links im Bild."
}
```

### Realtime API

Die Realtime API eignet sich später für:

- Voice-Interaktion
- niedrige Latenz
- WebRTC im Browser
- Audio-Ein- und Ausgabe
- Tool Calls aus laufender Konversation

Für den ersten MVP ist Realtime nicht nötig. Zuerst sollte eine robuste Text-/REST- und VISCA-Basis entstehen.

---

## 8. VISCA-over-IP für Tail Air

### Offizielle Grundlage

Die OBSBOT-Dokumentation beschreibt VISCA als professionelles Kamerasteuerungsprotokoll für Zoom, Fokus, Belichtung, Weißabgleich und PTZ-nahe Funktionen. Für die Tail Air ist entscheidend: **Tail Air unterstützt VISCA over IP, nicht VISCA over UART**.

### Firmware-Hinweis

Die OBSBOT-Downloadseite führt für die Tail-Air-Firmware **v5.0.16.1** unter anderem folgende Punkte auf:

- VISCA-over-IP Auto-Discovery
- VISCA-over-IP-Kompatibilität mit AVKANS-Keyboards
- Bugfixes

Daher sollte vor Tests geprüft werden, ob die Kamera auf aktueller Firmware läuft.

### Implementierungshinweis

VISCA-over-IP-Implementierungen unterscheiden sich zwischen Herstellern. Ein Erfahrungsbericht zur Tail Air nennt UDP-Port 52381 und unterscheidet zwischen "raw" und "encapsulated" VISCA-over-IP. Das ist kein offizieller OBSBOT-Standardtext, aber als technischer Hinweis für die Implementierung wertvoll.

Daraus folgt:

```text
Der Controller sollte konfigurierbar sein:
- transport: udp | tcp
- port: konfigurierbar, Default experimentell 52381
- packet_format: raw_visca | encapsulated_visca
```

Codex sollte die echten Hex-Kommandos nicht raten, sondern aus der OBSBOT-VISCA-Tabelle übernehmen.

---

## 9. Safety Layer

Der Safety Layer ist Pflicht. Das Modell darf nie direkt rohe Netzwerkpakete oder Shell-Kommandos senden.

### Mindestregeln

- maximale Pan-Geschwindigkeit
- maximale Tilt-Geschwindigkeit
- maximale Zoom-Geschwindigkeit
- maximale Bewegungsdauer
- automatische Stop-Anweisung nach jeder Continuous-Move-Bewegung
- erlaubte Presets als Whitelist
- globaler Not-Aus
- Dry-Run-Modus
- vollständiges Command Logging
- keine Dauerverfolgung ohne explizite Nutzeraktivierung
- keine Analyse sensibler Bildschirminhalte ohne Freigabe

### Beispiel

```python
MAX_DURATION_MS = 1000
MAX_PAN_SPEED = 0.4
MAX_TILT_SPEED = 0.3
MAX_ZOOM_SPEED = 0.2

def clamp_ptz_command(cmd):
    cmd["pan"] = max(-MAX_PAN_SPEED, min(MAX_PAN_SPEED, cmd["pan"]))
    cmd["tilt"] = max(-MAX_TILT_SPEED, min(MAX_TILT_SPEED, cmd["tilt"]))
    cmd["zoom"] = max(-MAX_ZOOM_SPEED, min(MAX_ZOOM_SPEED, cmd["zoom"]))
    cmd["duration_ms"] = max(50, min(MAX_DURATION_MS, cmd["duration_ms"]))
    return cmd
```

---

## 10. Tool-Interface

Das Modell sollte nur abstrakte Tools sehen.

### `ptz_move`

```json
{
  "name": "ptz_move",
  "description": "Move the PTZ camera for a short, bounded duration.",
  "parameters": {
    "type": "object",
    "properties": {
      "pan": { "type": "number", "minimum": -1, "maximum": 1 },
      "tilt": { "type": "number", "minimum": -1, "maximum": 1 },
      "zoom": { "type": "number", "minimum": -1, "maximum": 1 },
      "duration_ms": { "type": "integer", "minimum": 50, "maximum": 1000 },
      "reason": { "type": "string" }
    },
    "required": ["pan", "tilt", "zoom", "duration_ms", "reason"]
  }
}
```

### `ptz_stop`

```json
{
  "name": "ptz_stop",
  "description": "Immediately stop all PTZ movement.",
  "parameters": {
    "type": "object",
    "properties": {},
    "required": []
  }
}
```

### `ptz_goto_preset`

```json
{
  "name": "ptz_goto_preset",
  "description": "Move the PTZ camera to a named preset.",
  "parameters": {
    "type": "object",
    "properties": {
      "preset": {
        "type": "string",
        "enum": ["home", "door", "whiteboard", "speaker_area", "desk", "wide"]
      }
    },
    "required": ["preset"]
  }
}
```

### `set_tracking_target`

```json
{
  "name": "set_tracking_target",
  "description": "Set the local CV tracker target.",
  "parameters": {
    "type": "object",
    "properties": {
      "target_description": { "type": "string" },
      "bbox": {
        "type": "object",
        "properties": {
          "x": { "type": "number" },
          "y": { "type": "number" },
          "w": { "type": "number" },
          "h": { "type": "number" }
        },
        "required": ["x", "y", "w", "h"]
      }
    },
    "required": ["target_description"]
  }
}
```

---

## 11. Codex-Arbeitsaufträge

### Ticket 1: Projektgrundlage und MockPTZ

```text
Erstelle ein Python/FastAPI-Projekt:

app/
  main.py
  config.py
  safety.py
  ptz/
    base.py
    mock.py
  tests/

Implementiere:
- PTZController Interface
- MockPTZController
- Safety Layer
- REST API:
  POST /ptz/move
  POST /ptz/stop
  POST /ptz/preset/{name}
  GET /ptz/status
  POST /command

/command soll zunächst ohne OpenAI funktionieren:
- "stop" → stop
- "home" → preset home
- "left" → move left
- "right" → move right
- "up" → move up
- "down" → move down
- "zoom in" → zoom in
- "zoom out" → zoom out

Schreibe Unit Tests für Safety Layer, Mock Controller und REST-Endpunkte.
```

### Ticket 2: VISCA Packet Builder

```text
Implementiere:

ptz/
  visca_packet.py
  command_map.py

Anforderungen:
- raw_visca Packet Format
- encapsulated_visca Packet Format
- Sequenznummern für encapsulated Modus
- Hex-Logging
- Fehler bei unbekannten Kommandos
- Unit Tests für Packet Builder

Wichtig:
Die echten OBSBOT-Hex-Kommandos sollen aus der offiziellen OBSBOT Tail Air VISCA-over-IP-Tabelle übernommen werden. Keine geratenen Hex-Kommandos produktiv verwenden.
```

### Ticket 3: OBSBOT Tail Air VISCA Controller

```text
Implementiere ObsbotTailAirViscaController:

Konfiguration aus .env:
- OBSBOT_HOST
- OBSBOT_PORT
- OBSBOT_TRANSPORT=udp
- OBSBOT_PACKET_FORMAT=encapsulated_visca

Funktionen:
- move(pan, tilt, zoom, duration_ms)
- stop()
- goto_preset(name)
- get_status()
- send_raw(payload: bytes)
- send_command(name: str, params: dict)

Anforderungen:
- UDP zuerst
- TCP optional vorbereiten
- Timeouts
- Retry-Strategie
- Logging aller gesendeten und empfangenen Bytes
- Stop nach Bewegung
```

### Ticket 4: Frame Source

```text
Implementiere frame_source.py:

Quellen:
- Standbilddatei für Tests
- RTSP URL
- optional OBS Snapshot Endpoint
- optional UVC/OpenCV Capture

Funktionen:
- get_latest_frame() -> JPEG bytes
- get_frame_as_base64()
- save_snapshot(path)

Anforderungen:
- nicht blockierend
- letzter Frame wird gecached
- Fehlerstatus, falls Quelle nicht erreichbar
```

### Ticket 5: AI Director

```text
Implementiere ai_director.py:

Input:
- aktueller Frame
- User-Befehl
- erlaubte Tools
- aktueller PTZ-Status

Output:
- Textantwort oder strukturierter Tool Call:
  ptz_move
  ptz_stop
  ptz_goto_preset
  set_tracking_target

Anforderungen:
- keine Shell-Kommandos
- keine rohen VISCA-Kommandos vom Modell
- JSON-Schema validieren
- ungültige Outputs ablehnen
- alle Aktionen durch Safety Layer
```

### Ticket 6: Follow Mode

```text
Implementiere lokalen Follow Mode:

Input:
- Zielbeschreibung oder initiale Bounding Box
- laufende Frames

Logik:
- Zielzentrum berechnen
- Bildzentrum berechnen
- Deadzone definieren
- bei Abweichung kleine PTZ-Korrektur
- bei Zielverlust stoppen
- bei Zielverlust AI/User um Entscheidung bitten

Wichtig:
Kein GPT-Aufruf pro Frame.
```

---

## 12. Risiken und Gegenmaßnahmen

### Technisches Risiko: VISCA-Details

**Risiko:** Tail-Air-VISCA-Paketformat, Port oder Kommandos unterscheiden sich von Standardbeispielen.  
**Gegenmaßnahme:** Packet Builder konfigurierbar bauen; echte Kommandotabelle verwenden; mit Packet Sender und Mock-Modus testen.

### Technisches Risiko: Latenz

**Risiko:** Vision-Modell ist für kontinuierliche PTZ-Regelung zu langsam.  
**Gegenmaßnahme:** AI nur für semantische Entscheidungen; lokales Tracking für schnelle Regelung.

### Sicherheitsrisiko: unkontrollierte Bewegung

**Risiko:** Modell erzeugt zu starke oder zu lange Bewegungen.  
**Gegenmaßnahme:** Safety Layer, Dauerlimits, Clamp, Stop nach Bewegung, Not-Aus.


### UX-Risiko: falsche Zielinterpretation

**Risiko:** Modell wählt falsche Person oder falsches Objekt.  
**Gegenmaßnahme:** Bei Unsicherheit nachfragen; visuelle Markierung im UI; Zielbestätigung vor Follow Mode.

---


---

## 14. Entscheidungsmatrix

| Kriterium | Variante B: Presets | Variante C: AI Director | Variante D: Follow Cam |
|---|---:|---:|---:|
| Implementierungsaufwand | niedrig | mittel | hoch |
| Demo-Wert | mittel | hoch | sehr hoch |
| Technisches Risiko | niedrig | mittel | hoch |
| Sicherheitsaufwand | niedrig | mittel | hoch |
| Abhängigkeit von Vision | keine | mittel | hoch |
| Empfehlung | Milestone 2 | Milestone 4 | Milestone 6 |

---

## 15. Schlussfolgerung

Das Projekt ist als Gimmick und technische Demo sehr gut realisierbar. Der entscheidende Punkt ist die Architekturtrennung:

```text
AI entscheidet semantisch.
Safety Layer begrenzt.
VISCA Controller steuert.
Lokales Tracking regelt schnell.
```

Für die OBSBOT Tail Air sollte Codex zuerst eine saubere, testbare VISCA-over-IP-Basis bauen. Danach kann die OpenAI-Integration über Vision/Responses und später über Realtime/WebRTC ergänzt werden. Dadurch bleibt der Prototyp beherrschbar, sicher und erweiterbar.

---

## Quellen

1. OpenAI: Realtime API. https://platform.openai.com/docs/guides/realtime/
2. OpenAI: Realtime API with WebRTC. https://platform.openai.com/docs/guides/realtime-webrtc
3. OpenAI: Images and vision. https://platform.openai.com/docs/guides/images-vision
4. OpenAI: Responses API Reference. https://platform.openai.com/docs/api-reference/responses/create
5. OBSBOT: Tail Series VISCA over IP Guide. https://www.obsbot.com/fr/explore/obsbot-tail-air/visca-over-ip
6. OBSBOT: Tail Air Download / Firmware. https://www.obsbot.com/de/download/obsbot-tail-air
7. OBSBOT: Tail Air IP Address Settings. https://www.obsbot.com/it/explore/obsbot-tail-air/ip-address
8. OBSBOT: Tail Air Product Page. https://www.obsbot.com/obsbot-tail-air-streaming-camera/
9. Jon Skeet: Variations in the VISCA protocol. https://codeblog.jonskeet.uk/2023/11/25/variations-in-the-visca-protocol/
