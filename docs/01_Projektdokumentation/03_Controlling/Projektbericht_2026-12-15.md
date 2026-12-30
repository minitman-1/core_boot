# Projektbericht: core_boot

**Stichtag:** 15. Dezember 2026  
**Projekt:** core_boot / AI Tail Air Director  
**Status:** Entwicklungsstand mit sicherem Mock-Standard; Live-Hardwarebetrieb nur nach bewusster Freigabe.

## Zweck und Ergebnis

Das Projekt stellt die Kamera-, Sicherheits- und Bedieninfrastruktur für eine spätere Kleidungsanalyse bereit. Der aktuelle Schwerpunkt ist nicht die Klassifikation von Kleidung, sondern die kontrollierte Führung einer OBSBOT Tail Air: PTZ-Bewegungen, Presets, Frame-Erfassung, visuelle Szenenbeschreibung und lokales Folgen eines gewählten Ziels.

Die Anwendung ist als FastAPI-Dienst mit Web-Oberfläche umgesetzt. Sie startet standardmäßig mit `PTZ_BACKEND=mock` und `DRY_RUN=true`; dadurch sind Entwicklung und API-Tests ohne reale Kamerabewegung möglich.

## Lieferumfang

| Bereich | Aktueller Stand |
|---|---|
| Bedienung | Web-UI für Status, PTZ, Presets, Frames und Follow-Modus |
| API | 23 HTTP-Endpunkte für Health, Konfiguration, PTZ, Frames, Presets, Director und Follow |
| Sicherheit | Begrenzung von Geschwindigkeit und Dauer, erlaubte Presets, Notstopp-Zustand, explizite Live-Freigabe beim Follow-Modus |
| Kamera | Mock-, Dry-Run- und OBSBOT/VISCA-Backend; REST für Presets, RTSP und Reset |
| Vision | Strukturierte Szenenbeschreibung und Vorschläge; Bewegung erst nach serverseitiger Bestätigung |
| Follow | Einmalige Zielwahl, lokaler OpenCV-MIL-Tracker, Totzone, Erscheinungsprüfung und Abbruchbedingungen |
| Qualität | 61 vorhandene Testfunktionen für API, Safety, PTZ, REST, Vision, Proposals und Follow |

## Wesentliche Entscheidungen

- Ein Sprach- oder Vision-Modell erzeugt keine direkten VISCA-Bytes. Alle Bewegungswünsche durchlaufen die Safety-Schicht.
- Der Standardmodus ist Mock; OBSBOT mit `DRY_RUN=true` öffnet keine Bewegungspfade.
- Ein Vision-Vorschlag wird serverseitig gespeichert und kann genau einmal bestätigt oder verworfen werden.
- Der Follow-Modus startet bei echter OBSBOT-Hardware nur mit `confirm_live=true`. Seine Standardwerte begrenzen die Laufzeit auf 30 Sekunden und deaktivieren automatische PTZ-Korrekturen (`max_corrections=0`).
- Externe SDK- und REST-Unterlagen liegen getrennt unter `docs/05_Referenzmaterial_Extern/`; sie sind Referenzmaterial, keine automatisch übernommene Spezifikation.

## Risiken und offene Punkte

| Thema | Auswirkung | Nächster Schritt |
|---|---|---|
| TestClient unter Python 3.14 | Die HTTP-TestClient-Suite hing in der lokalen Umgebung; dies war auch mit einer Minimal-App reproduzierbar. | Vollständigen API-Testlauf mit Python 3.12 oder 3.13 wiederholen. |
| Live-Hardware | VISCA, RTSP und REST hängen von Kamera, Netzwerk und expliziter Freigabe ab. | Erst im Dry-Run, danach gedrosselt und beobachtet validieren. |
| Zielverfolgung | Lokaler MIL-Tracker kann trotz Appearance-Prüfung bei schwierigen Szenen versagen. | Reale Follow-Szenarien mit dokumentierten Abbruchbedingungen testen. |
| Kleidungsanalyse | Noch kein Analyse- oder Klassifikationspfad im produktiven Code. | Auf der bestehenden Frame- und Sicherheitsinfrastruktur separat planen. |
| Projektstruktur | Aktiver Code liegt historisch unter `app/`, nicht unter `src/`. | Nur mit eigener Migrationsplanung umstellen; Imports und Tests hängen am aktuellen Pfad. |

## Nächste Meilensteine

1. Reproduzierbaren Test-Interpreter festlegen und die gesamte Test-Suite ausführen.
2. Kameraverbindung und REST/RTSP im Dry-Run prüfen.
3. Live-Follow mit niedrigen Limits und dokumentierter Abnahme testen.
4. Kleidungsanalyse als separaten, testbaren Anwendungspfad spezifizieren.

## Referenzen

- [Systemarchitektur](../../03_Technische_Systemdokumentation/01_Architektur_Design/Systemarchitektur.md)
- [Betrieb und Konfiguration](../../03_Technische_Systemdokumentation/04_Deployment_Betrieb/Betrieb_und_Konfiguration.md)
- [Teststrategie](../../03_Technische_Systemdokumentation/05_Testdokumentation/Teststrategie.md)
- [Änderungsverlauf](../../../CHANGELOG.md)
