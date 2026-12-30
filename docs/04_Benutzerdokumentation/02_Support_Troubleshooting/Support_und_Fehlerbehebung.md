# Support und Fehlerbehebung

| Symptom | Wahrscheinliche Ursache | Maßnahme |
|---|---|---|
| Oberfläche nicht erreichbar | Uvicorn läuft nicht oder falscher Port | Startbefehl prüfen; `http://127.0.0.1:8014/` öffnen. |
| Snapshot liefert `404` | Kein Frame verfügbar | Frame-Quelle starten und Kamera-/RTSP-Verbindung prüfen. |
| `/frame/start` liefert `503` | Kamera-REST, RTSP oder OpenCV nicht verfügbar | `last_error` in `/frame/status` lesen; Netzwerk und Konfiguration prüfen. |
| Bewegung wird abgelehnt | Notstopp aktiv, Preset nicht erlaubt oder Eingabe ungültig | Status und erlaubte Presets prüfen; Stop-Zustand zurücksetzen. |
| Keine reale Bewegung | Mock-Modus oder Dry-Run aktiv | Nur bei geplanter Live-Prüfung `PTZ_BACKEND=obsbot` und `DRY_RUN=false` setzen. |
| Follow startet nicht | Kein Frame oder keine Zielbox aus Vision | Aktuellen Frame sicherstellen; Zielbeschreibung präzisieren. |
| Follow stoppt sofort | Frameverlust, Trackerfehler oder Appearance-Mismatch | `GET /follow/status` lesen; Beleuchtung, Ziel und Stream prüfen. |
| Vision-Auswertung schlägt fehl | Kein API-Schlüssel, Netzwerk- oder Dienstfehler | `OPENAI_API_KEY` als Umgebungsvariable setzen und Dienststatus prüfen. |
| Tests hängen bei API-Tests | Lokale Python-3.14/TestClient-Inkompatibilität | Vollständigen Testlauf mit Python 3.12 oder 3.13 ausführen. |

## Informationen für einen Supportfall

Dokumentieren Sie vor einer Fehlermeldung:

- Zeitpunkt und ausgeführte Aktion,
- aktives PTZ-Backend und `DRY_RUN`-Status,
- Antwort von `/health`, `/ptz/status`, `/frame/status` oder `/follow/status`,
- den genauen Fehlertext ohne Zugangsdaten,
- bei Hardwarefällen Netz- und Kamerastatus.

Keine `.env`-Datei oder API-Schlüssel in Tickets, Logs oder Screenshots teilen.
