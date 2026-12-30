# Funktions- und Sicherheitsanforderungen

## Zielbild

Das System soll eine OBSBOT Tail Air für eine spätere Kleidungsanalyse sicher bedienen und beobachten können. Die Kamera kann über eine Web-UI und HTTP-API gesteuert werden. Automatisierte Bildauswertung darf nur begrenzte, nachvollziehbare Vorschläge erzeugen.

## Funktionale Anforderungen

| ID | Anforderung | Nachweis im System |
|---|---|---|
| F-01 | Dienst stellt Gesundheits- und Konfigurationsstatus bereit. | `GET /health`, `GET /config` |
| F-02 | Bediener können Pan, Tilt, Zoom, Stop, Reset und benannte Presets auslösen. | PTZ-Endpunkte und Textkommando-Mapping |
| F-03 | Manuelle Bewegungen akzeptieren Richtung, Winkel und Geschwindigkeit. | `POST /ptz/manual` |
| F-04 | Das System kann RTSP vorbereiten, Frames verwalten und einen JPEG-Snapshot ausgeben. | Frame-Quelle und `/frame/*` |
| F-05 | Eine visuelle Anfrage liefert eine strukturierte Szenenbeschreibung ohne automatische Bewegung. | `POST /director/command` |
| F-06 | Eine Kameraempfehlung muss vor Ausführung serverseitig bestätigt werden. | `/director/proposals/{proposal_id}/confirm` |
| F-07 | Der Follow-Modus wählt ein Ziel einmalig aus und verfolgt es lokal. | `/follow/start`, `LocalFollowService` |
| F-08 | Presets können gelesen, aufgerufen und gesetzt werden. | `/presets` und zugehörige POST-Endpunkte |

## Sicherheitsanforderungen

| ID | Anforderung | Umsetzung |
|---|---|---|
| S-01 | Die Standardkonfiguration darf keine Hardware bewegen. | `ptz_backend=mock`, `dry_run=true` |
| S-02 | Pan-, Tilt-, Zoom-Geschwindigkeit und Bewegungsdauer müssen begrenzt werden. | `SafetyLayer.clamp_move` mit `AppConfig`-Grenzen |
| S-03 | Nur explizit erlaubte Presets dürfen aufgerufen werden. | `SafetyLayer.validate_preset` |
| S-04 | Ein aktiver Notstopp verhindert Bewegungen und Presets. | `SafetyLayer.assert_can_move` |
| S-05 | Vision-Ergebnisse dürfen keine ausführbaren Hardwarebytes enthalten. | Semantische Vorschläge, danach Safety-Schicht |
| S-06 | Live-Follow auf OBSBOT benötigt eine explizite Bestätigung. | `confirm_live=true` |
| S-07 | Follow endet bei Laufzeitlimit, Korrekturlimit, Frame-Verlust, Trackerfehler oder Appearance-Mismatch. | Abbruchlogik im Follow-Service |

## Qualitäts- und Betriebsanforderungen

- Die API soll lokal über Uvicorn auf Port 8014 betrieben werden können.
- Konfiguration erfolgt über Umgebungsvariablen; `.env` wird derzeit nicht automatisch eingelesen.
- Tests dürfen keine echte Hardware voraussetzen; Mock und Dry-Run müssen die Standardpfade abdecken.
- Laufzeitdaten gehören nach `data/runtime/`; externe Eingangsdaten werden nicht verändert.

## Nicht im aktuellen Lieferumfang

- Produktive Kleidungsklassifikation oder Taxonomie-Auswertung.
- Garantierte Personenerkennung oder biometrische Identifikation.
- Unbegrenzte, autonome Kamerabewegung.
- Eine Zusage, dass NDI und RTSP parallel durch die Kamera bereitgestellt werden.
