# AI Tail Air Director - Umsetzungsbericht

Stand: 2026-06-28

## Kurzfassung

Der AI Tail Air Director ist als paralleler Entwicklungspfad zur spaeteren
Kleidungsanalyse angelegt. Ziel war, eine sichere und testbare Grundlage fuer
Kamerasteuerung, Frame-Erfassung, Vision-Auswertung und lokale Zielverfolgung
mit einer OBSBOT Tail Air aufzubauen.

Der Pfad ist inzwischen lauffaehig: Es gibt eine FastAPI-App, eine Web-UI,
Mock- und Live-PTZ-Controller, Safety-Regeln, OBSBOT-REST-Integration,
RTSP-Snapshots, OpenAI-Vision-Zielauswahl und einen lokalen Follow-Modus.

Aktuelle App-Version: `0.10.0`.

## Ausgangspunkt

Der Bericht
`docs/03_Technische_Systemdokumentation/01_Architektur_Design/bericht_ai_tail_air_director.md`
beschreibt ein Zielbild:

- Kamera sieht ueber Videostream oder Snapshot.
- AI beschreibt die Szene und waehlt bei Bedarf ein Ziel.
- PTZ-Bewegungen laufen nicht direkt aus der AI heraus, sondern ueber einen
  Safety Layer.
- Die OBSBOT Tail Air wird primaer ueber VISCA over IP gesteuert.
- Video- und Steuerpfad bleiben getrennt.

Dieses Zielbild wurde nicht als Ersatz fuer die Kleidungsanalyse umgesetzt,
sondern als vorbereitender Parallelpfad.

## Umgesetzte Bausteine

### App und API

Die neue App-Schicht liegt unter `app/` und stellt eine FastAPI-Anwendung
bereit. Wichtige Endpunkte:

- `/` fuer die Web-UI
- `/health` und `/config` fuer Betriebsstatus
- `/ptz/move`, `/ptz/stop`, `/ptz/status` fuer PTZ
- `/ptz/manual` fuer manuelle PTZ-Schritte mit Winkel und Geschwindigkeit
- `/ptz/reset` fuer die echte PTZ-Nullstellung der OBSBOT Tail Air
- `/frame/start`, `/frame/stop`, `/frame/status`, `/frame/snapshot`
- `/presets`, `/presets/{id}/set`, `/presets/{id}/call`
- `/director/command`
- `/director/proposals/{proposal_id}/confirm`
- `/director/proposals/{proposal_id}/cancel`
- `/follow/start`, `/follow/stop`, `/follow/status`

### Betriebsmodi

Der sichere Default ist Mock-PTZ:

```text
PTZ_BACKEND=mock
DRY_RUN=true
```

Live-OBSBOT-Bewegungen sind nur aktiv, wenn der Server explizit mit
OBSBOT-Backend und ausgeschaltetem Dry-Run gestartet wird:

```text
PTZ_BACKEND=obsbot
DRY_RUN=false
```

Fuer Live-Tests wurden gedrosselte Geschwindigkeits- und Dauergrenzen genutzt.

### Safety Layer

Alle PTZ-Bewegungen laufen durch eine zentrale Sicherheitslogik. Diese begrenzt:

- Pan-Geschwindigkeit
- Tilt-Geschwindigkeit
- Zoom-Geschwindigkeit
- Mindestdauer
- Maximaldauer
- Preset-Eingaben

Das parametrisierte manuelle Verfahren nimmt Winkel und Geschwindigkeit aus der
UI entgegen. Da die aktuelle VISCA-Schicht Richtung, Geschwindigkeit und Dauer
sendet, ist der Winkel eine begrenzte Schrittweite und keine absolute
Positionsgarantie. Die Schrittweite wird in eine sichere Dauer umgerechnet, die
Geschwindigkeit wird je Achse geklemmt.

Der globale Stop beendet auch einen aktiven Follow-Modus.

### OBSBOT-Integration

Die Tail Air wird ueber zwei getrennte Wege eingebunden:

- VISCA over IP fuer PTZ-Bewegungen
- OBSBOT-REST-API fuer RTSP, Presets und PTZ-Reset

Die VISCA-Matrix wurde fuer Pan, Tilt, diagonale Bewegungen, Zoom, Stop und
AI-Tracking-Kommandos ausgebaut. Vor erster Live-Bewegung wird das
kameraeigene AI-Tracking deaktiviert, damit externe PTZ-Kommandos nicht mit der
internen Kameraautomatik konkurrieren.

Die Nullstellung ist bewusst nicht mit dem Preset `Home` gleichgesetzt.
`Home` bleibt eine gespeicherte Ausgangsposition, waehrend `/ptz/reset` die
OBSBOT-REST-Funktion `/camera/sdk/ptz/reset` nutzt und die echte
Reset-/Neutralposition der Kamera anfaehrt.

### Frame-Quelle

Die Frame-Quelle nutzt den RTSP-Stream der OBSBOT Tail Air ueber OpenCV. Die UI
kann Frames starten, stoppen und Snapshots anzeigen. Der getestete Pfad war:

```text
rtsp://192.168.0.105/stream1
```

### OpenAI Vision

OpenAI Vision wird fuer strukturierte Szenenbeschreibung und Zielauswahl
verwendet. Der Director sendet ein aktuelles JPEG und erwartet validierte,
strukturierte Antworten.

Wichtig: Die Bildanalyse bewegt die Kamera nicht direkt. Bei einer
Kameraempfehlung entsteht zunaechst ein serverseitig gespeicherter Vorschlag,
der in der UI bestaetigt oder verworfen werden muss.

### PTZ-Vorschlaege mit Bestaetigung

Ein Vision-Vorschlag wird fuer kurze Zeit serverseitig gespeichert. Die UI
sendet bei `Execute` nur die Vorschlags-ID zurueck, nicht eigene Bewegungswerte.
Der Vorschlag ist einmalig verwendbar und laeuft erneut durch den Safety Layer.

Damit bleibt die Hardwarebewegung kontrolliert, nachvollziehbar und begrenzt.

### Lokaler Follow-Modus

Der Follow-Modus nutzt OpenAI Vision einmal zur Zielauswahl und zur initialen
Zielbox. Danach laeuft die Verfolgung lokal mit OpenCV.

Parameter pro Start:

```json
{
  "max_duration_seconds": 30,
  "max_corrections": 0
}
```

`max_corrections: 0` bedeutet Track-only: Die Box wird verfolgt und angezeigt,
aber es werden keine PTZ-Korrekturen ausgefuehrt.

Die Totzone verhindert unruhige Mikrobewegungen. Nur wenn das Zentrum der
Zielbox ausserhalb der Totzone liegt, entsteht eine kleine Pan-/Tilt-Korrektur.
Korrekturen sind zeitlich begrenzt und durch den Safety Layer abgesichert.

### Zielverlust-Erkennung

Ein lokaler MIL-Tracker kann nach Entfernen des Objekts auf Hintergrunddetails
driften. Deshalb wird `tracker.update(): ok` nicht als alleiniger Zielnachweis
akzeptiert.

Beim Start wird ein HSV-Farb-/Helligkeitsfingerabdruck des Zielausschnitts
gespeichert. Wenn die Aehnlichkeit mehrere Frames lang unter einen Grenzwert
faellt, stoppt Follow mit:

```text
Target lost: appearance mismatch
```

Die UI entfernt dann die Zielbox.

## Getesteter Stand

Automatisierte Tests:

```text
61 passed, 1 warning
```

Die verbleibende Warnung betrifft eine bekannte TestClient-Deprecation aus dem
FastAPI-/Starlette-Umfeld.

Manuell getestet:

- Web-UI startet und zeigt Status.
- Mock-PTZ bewegt keine Hardware.
- OBSBOT-REST liefert Presets.
- Preset-Speichern und Preset-Laden funktionieren.
- RTSP-Snapshot wird angezeigt.
- OpenAI Vision beschreibt Kameraframes und liefert Zielboxen.
- PTZ-Vorschlaege werden erst nach Bestaetigung ausgefuehrt.
- Follow zeigt Zielbox und Status.
- Echte PTZ-Nullstellung ist als eigener Button und API-Endpunkt vorhanden.
- Manuelle PTZ-Schritte koennen mit Winkel und Geschwindigkeit ausgefuehrt
  werden; die UI zeigt die aktuellen Maximalwerte.
- Tetra-Pak-Test:
  - Ziel wird erkannt.
  - Bei Entfernen des Zielobjekts verschwindet die Box.
  - Status meldet `Target lost: appearance mismatch`.

## Offene Punkte

- Aktuelle Live-Follow-Version mit gedrosselten PTZ-Grenzen erneut gegen echte
  OBSBOT-Hardware testen.
- Zielbox und Totzone optional gemeinsam visualisieren.
- Follow-Parameter fuer Totzone und Appearance-Schwelle optional in die UI
  aufnehmen.
- Alte lokal gestartete Uvicorn-Server bei Bedarf sauber aufraeumen.
- Spaetere Kleidungsanalyse auf diesem Pfad aufsetzen.

## Bewertung

Der erreichte Stand ist mehr als ein Mock-Prototyp: Die wesentlichen technischen
Grenzen zwischen AI, UI, Safety, Frame-Quelle und Hardware sind vorhanden. Fuer
die weitere Arbeit ist besonders wertvoll, dass derselbe Bedienpfad in Mock,
Dry-Run und Live genutzt werden kann.

Die Kleidungsanalyse ist damit noch nicht geloest, aber sie bekommt eine stabile
Basis: Kamera sehen, Ziel waehlen, Ziel lokal verfolgen, Bewegung begrenzen,
Hardware bewusst freigeben.
