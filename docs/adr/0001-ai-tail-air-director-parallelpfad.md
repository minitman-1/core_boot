# ADR 0001: AI Tail Air Director als Parallelpfad

## Status

Accepted

## Datum

2026-06-27

## Kontext

Das urspruengliche Projektziel bleibt eine Kleidungsanalyse. Fuer dieses Ziel
werden spaeter robuste Bildanalyse, Szenenverstaendnis, Zielauswahl und eine
kontrollierte Kamerafuehrung benoetigt.

Parallel dazu wurde der Bericht
`docs/03_Technische_Systemdokumentation/01_Architektur_Design/bericht_ai_tail_air_director.md`
erstellt. Darin wird ein System skizziert, das eine OBSBOT Tail Air ueber einen
sicheren Steuerpfad als AI Camera Director nutzbar macht.

Die OBSBOT Tail Air soll nicht direkt durch ein Sprachmodell bewegt werden.
Kamerabewegungen muessen begrenzt, pruefbar und bei Live-Hardware bewusst
freigegeben sein.

## Entscheidung

Der AI Tail Air Director wird als eigenstaendiger, lauffaehiger Parallelpfad
aufgebaut. Er ist nicht die Kleidungsanalyse selbst, sondern die
Kamera-, Sicherheits-, Frame- und Bedieninfrastruktur, auf die spaeter eine
Kleidungsanalyse aufsetzen kann.

Die Architektur trennt bewusst:

- Web/API-Schicht
- Sicherheitslogik
- PTZ-Controller
- Frame-Erfassung
- semantische Vision-Auswertung
- lokale Zielverfolgung
- Hardware-spezifische OBSBOT-Kommunikation

Der sichere Default ist Mock-PTZ. Echte Hardwarebewegungen brauchen explizite
Konfiguration und bei Live-Follow zusaetzliche Bestaetigung.

## Begruendung

Diese Trennung reduziert Risiko und macht den Entwicklungsstand testbar:

- Mock-Modus erlaubt UI- und API-Tests ohne Kamerabewegung.
- Dry-Run erlaubt OBSBOT-Konfiguration ohne VISCA-Ausfuehrung.
- Live-Modus bleibt bewusst getrennt und kann gedrosselt gestartet werden.
- OpenAI Vision wird fuer semantische Zielauswahl eingesetzt, aber nicht fuer
  jedes Videoframe.
- Der lokale Follow-Modus nutzt OpenAI nur einmal und verfolgt danach lokal mit
  OpenCV.
- PTZ-Vorschlaege werden serverseitig gespeichert und muessen bestaetigt werden.
- Bewegungswerte aus dem Browser werden bei bestaetigten Vorschlaegen nicht
  blind vertraut.

## Konsequenzen

Positive Konsequenzen:

- Der Pfad ist schrittweise testbar.
- Die Kamera kann mit echten Sicherheitsgrenzen bewegt werden.
- Die spaetere Kleidungsanalyse bekommt eine nutzbare technische Grundlage.
- Hardware-nahe Risiken bleiben isoliert.
- Semantische Bildanalyse und schnelle Regelung sind getrennt.

Kosten und Einschraenkungen:

- Es gibt mehr Module als bei einem monolithischen Prototyp.
- Mock-, Dry-Run- und Live-Verhalten muessen konsistent gehalten werden.
- Der lokale MIL-Tracker kann driften; deshalb wurde eine zusaetzliche
  Appearance-Pruefung eingefuehrt.
- Live-Follow ist erst nach Tests mit aktueller Serverversion und gedrosselten
  PTZ-Grenzen als belastbar anzusehen.

## Alternativen

### Direkte LLM-Steuerung der Kamera

Verworfen. Ein Modell sollte keine ungebremsten PTZ-Kommandos direkt an
Hardware senden. Latenz, Fehlinterpretationen und fehlende Bewegungsgrenzen
waeren zu riskant.

### Kleidungsanalyse sofort integrieren

Zurueckgestellt. Ohne stabile Kamera-, Frame- und Sicherheitsinfrastruktur waere
die Kleidungsanalyse schwer reproduzierbar zu testen.

### ONVIF als primaerer Steuerpfad

Nicht gewaehlt. Der geplante Pfad fuer die OBSBOT Tail Air ist VISCA over IP,
ergaenzt durch die OBSBOT-REST-API fuer RTSP und Presets.

## Verweise

- `docs/03_Technische_Systemdokumentation/01_Architektur_Design/bericht_ai_tail_air_director.md`
- `docs/03_Technische_Systemdokumentation/01_Architektur_Design/ai_tail_air_director_status.md`
- `docs/03_Technische_Systemdokumentation/01_Architektur_Design/ai_tail_air_director_umsetzungsbericht.md`
- `CHANGELOG.md`

