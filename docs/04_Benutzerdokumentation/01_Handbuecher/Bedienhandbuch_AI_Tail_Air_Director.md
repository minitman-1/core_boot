# Bedienhandbuch: AI Tail Air Director

## Sicher starten

1. Anwendung mit der in [Betrieb und Konfiguration](../../03_Technische_Systemdokumentation/04_Deployment_Betrieb/Betrieb_und_Konfiguration.md) beschriebenen Konfiguration starten.
2. Im Browser `http://127.0.0.1:8014/` öffnen.
3. Prüfen, dass der Status das erwartete Backend zeigt. Für Übungen und Entwicklung muss es `mock` sein.

## PTZ bedienen

Die Oberfläche bietet Bewegungen nach links, rechts, oben, unten sowie Zoom. Eine manuelle Bewegung verwendet Richtung, Winkel und Geschwindigkeit. Das System begrenzt die Werte automatisch auf die konfigurierten Sicherheitsgrenzen.

- **Stop:** beendet die aktuelle PTZ-Bewegung und aktiven Follow-Modus.
- **Nullstellung:** setzt die Kamera zurück; im Mock-Modus ist dies eine Simulation.
- **Preset:** ruft nur die konfigurierten Namen `home`, `door`, `whiteboard`, `speaker_area`, `desk` und `wide` auf.

## Frame und Szenenbeschreibung

Starten Sie die Frame-Quelle, bevor Sie einen Snapshot oder eine visuelle Frage verwenden. Eine Anfrage wie „Was siehst du?“ erzeugt eine Beschreibung des vorhandenen Bildes. Sie bewegt die Kamera nicht selbst.

Wenn eine Szenenbeschreibung einen Kameraausschnitt empfiehlt, erscheint ein Vorschlag. Prüfen Sie diesen und bestätigen oder verwerfen Sie ihn. Nur eine Bestätigung kann eine PTZ-Aktion auslösen.

## Follow-Modus

Der Follow-Modus wählt mit einer einmaligen Vision-Auswertung ein Ziel und verfolgt es danach lokal. Er stoppt automatisch bei Problemen und zeigt Status, Fehler und Korrekturen an.

Sicherer Start:

1. Sicherstellen, dass ein aktueller Frame vorhanden ist.
2. Zielkommando eingeben.
3. Im Mock-Modus mit den Standardwerten starten: 30 Sekunden, null automatische Korrekturen.
4. Bei echter OBSBOT-Hardware die Live-Freigabe nur bewusst aktivieren.
5. Status beobachten und bei unerwartetem Verhalten sofort stoppen.

## Grenzen

Der Dienst ist keine Personenidentifikation und keine Kleidungsanalyse. Eine Szenenbeschreibung kann unsicher oder unvollständig sein. Verdeckungen, Frame-Verlust und Tracker-Drift führen bewusst zum Abbruch statt zu unbegrenzter Nachführung.
