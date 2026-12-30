# API-Referenz

**Basisadresse:** `http://127.0.0.1:8014`  
**Format:** JSON, soweit nicht anders angegeben.

## Status und Oberfläche

| Methode | Pfad | Zweck |
|---|---|---|
| GET | `/` | Web-Oberfläche |
| GET | `/health` | Dienststatus und aktives PTZ-Backend |
| GET | `/config` | Laufzeitkonfiguration ohne Geheimnisse |
| GET | `/ptz/status` | PTZ-Status einschließlich letzter Aktion |

## Frames

| Methode | Pfad | Zweck |
|---|---|---|
| POST | `/frame/start` | RTSP vorbereiten und Frame-Thread starten |
| POST | `/frame/stop` | Frame-Thread stoppen |
| GET | `/frame/status` | Status, RTSP-URL und letzten Fehler lesen |
| GET | `/frame/snapshot` | Aktuellen Frame als `image/jpeg` liefern; ohne Frame `404` |

## PTZ und Presets

| Methode | Pfad | Zweck |
|---|---|---|
| POST | `/ptz/move` | Begrenzte Bewegung ausführen |
| POST | `/ptz/manual` | Bewegung aus Richtung, Winkel und Geschwindigkeit ableiten |
| POST | `/ptz/stop` | Follow stoppen und PTZ anhalten |
| POST | `/ptz/reset` | Neutralstellung; im Mock-Modus simuliert |
| POST | `/ptz/preset/{name}` | Erlaubtes benanntes Preset aufrufen |
| GET | `/presets` | Kamera-Presets lesen |
| POST | `/presets/{preset_id}/call` | Preset-ID 0 bis 254 aufrufen |
| POST | `/presets/{preset_id}/set` | Preset-ID mit Namen speichern |
| POST | `/command` | Textkommando wie `links`, `stopp`, `nullstellung` oder `home` ausführen |

Beispiel für eine manuelle Bewegung:

```json
POST /ptz/manual
{"direction":"right","angle_degrees":5,"speed":0.2}
```

`direction` akzeptiert `left`, `right`, `up`, `down`, `zoom_in` und `zoom_out`. Winkel oberhalb von `MAX_MANUAL_ANGLE_DEGREES` führen zu `400`.

## Director und Vorschläge

| Methode | Pfad | Zweck |
|---|---|---|
| POST | `/director/command` | Regelbasiertes Kommando oder visuelle Anfrage verarbeiten |
| POST | `/director/proposals/{proposal_id}/confirm` | Einmaligen Vorschlag bestätigen und sicher ausführen |
| POST | `/director/proposals/{proposal_id}/cancel` | Vorschlag ohne Bewegung verwerfen |

Für visuelle Anfragen muss ein Frame vorhanden sein. Schlägt die Vision-Auswertung fehl, liefert der Dienst `503`; ohne Frame beschreibt die Antwort den fehlenden Zustand, statt eine Bewegung auszuführen.

## Follow-Modus

| Methode | Pfad | Zweck |
|---|---|---|
| POST | `/follow/start` | Ziel wählen und lokalen Tracker starten |
| POST | `/follow/stop` | Tracker und PTZ anhalten |
| GET | `/follow/status` | Ziel, Laufzeit, Korrekturen und Fehler lesen |

Beispiel:

```json
POST /follow/start
{
  "command":"Folge der Person",
  "confirm_live":false,
  "max_duration_seconds":30,
  "max_corrections":0
}
```

Bei OBSBOT-Livebetrieb muss `confirm_live` bewusst auf `true` gesetzt werden. `max_corrections=0` erlaubt keine automatischen Kamerakorrekturen.

## Fehlerkonvention

- `400`: ungültige oder nicht erlaubte Eingabe, etwa unbekanntes Kommando oder Preset.
- `404`: Frame oder Proposal nicht vorhanden.
- `422`: JSON entspricht nicht dem Pydantic-Schema.
- `503`: Kamera, REST-API oder Vision-Dienst nicht erreichbar.
