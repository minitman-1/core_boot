# Entwicklungs- und Umsetzungsbericht: AI Tail Air Director

**Datum:** 2026-07-02  
**Projekt:** AI Tail Air Director (Kamera-Steuerungsschicht und Bildanalyse-Prototyp)  
**Entwicklungspfad:** Parallelpfad zur späteren Integration in den *Clothing Analysator (Core Booth)*  
**Dokumenttyp:** Abschlussbericht und Systemdokumentation  

---

## 1. Kurzfassung und Projektüberblick

Der **AI Tail Air Director** wurde als robuster und testbarer Parallelpfad zur automatisierten Kamerasteuerung und Echtzeit-Bilderfassung entwickelt. Ziel war es, eine verlässliche Schnittstelle zur **OBSBOT Tail Air** aufzubauen, um Bewegungsbefehle (Pan, Tilt, Zoom) abzusichern, Live-Frames latenzfrei zu erfassen und das Regelverhalten über einen lokalen Tracker (oder die kameraspezifische Hardware-KI) zu steuern.

Die aktuelle Implementierung liegt in der Version `0.11.0` vor. Sie trennt konsequent den **Steuerungspfad** (VISCA over IP & REST) vom **Videopfad** (NDI / RTSP) und integriert einen umfassenden Sicherheits-Layer. Alle Entwicklungsstufen wurden durch eine Test-Suite mit **64 automatisierten Tests** (100% bestanden) abgesichert.

---

## 2. Systemarchitektur und Datenfluss

Das System basiert auf einer modularen, asynchronen FastAPI-Architektur. Das Zusammenspiel der einzelnen Schichten folgt dem Prinzip der klaren Zuständigkeitenteilung:

```mermaid
graph TD
    UI[Web-UI / Dashboard] -->|API-Befehle / Settings| API[FastAPI-Backend]
    Cam[OBSBOT Tail Air] -->|NDI / RTSP Video| FS[FrameSource]
    FS -->|Live-Frames| UI
    FS -->|Bilddaten| Tracker[MIL-Tracker / Appearance Check]
    API -->|Director Commands| AI[OpenAI Vision Director]
    AI -->|Vorschläge| API
    Tracker -->|Abweichung| SL[Safety Layer]
    API -->|Manuell / Bestätigt| SL
    SL -->|Gefilterte VISCA/REST-Pakete| PTZ[PTZController]
    PTZ -->|Motorensteuerung| Cam
```

*   **Semantische Ebene (AI):** Die künstliche Intelligenz (OpenAI Vision) trifft strategische Entscheidungen (Szenenbeschreibung, Bounding Box-Generierung) auf statischen Snapshots, steuert die Kamera jedoch niemals direkt.
*   **Regelungsebene (Local Tracker):** Für schnelle Korrekturen im Millisekundenbereich kommt ein lokaler OpenCV MIL-Tracker zum Einsatz, der die Bewegung innerhalb einer definierten Totzone überwacht.
*   **Sicherheitsebene (Safety Layer):** Alle Bewegungsbefehle passieren den Safety Layer, der Geschwindigkeiten drosselt, Fahrtzeiten limitiert und automatische Stop-Befehle absichert.
*   **Hardware-Ebene (VISCA & REST):** Der Controller übersetzt logische Befehle in binäre VISCA-over-IP-Pakete (UDP) oder REST-API-Aufrufe.

---

## 3. Umgesetzte Features im Detail

### 3.1. Resiliente Video-Erfassung (NDI & RTSP)
Die Bildquelle (`FrameSource`) unterstützt zwei Erfassungsmodi, die über die Runtime-Konfiguration (`FRAME_BACKEND`) gesteuert werden:
*   **RTSP-Modus:** Abruf des H.264-Streams der Kamera via OpenCV `VideoCapture`.
*   **NDI-Modus (Network Device Interface):** Startet den NDI-Modus der OBSBOT über REST und bindet den Live-Stream über `ndi-python` ein. BGRX-Frames werden direkt im Speicher zu BGR konvertiert. Dies reduziert die Latenz auf **< 100 ms** und bildet die Grundlage für präzises Tracking.

### 3.2. Manuelle Videoaufzeichnungsfunktion (Option B)
Der Bilderfassungs-Thread der `FrameSource` kann den Videostrom blockierungsfrei in eine MP4-Datei schreiben:
*   **Technik:** Nutzung von OpenCVs `VideoWriter` mit dem hocheffizienten `mp4v`-MPEG-4-Codec. Die Aufnahmen werden im Ordner `recordings/` gespeichert.
*   **Echtzeit-Overlay (Burn-In):** Während des aktiven Follow-Modus zeichnet der Hintergrund-Writer die Grenzen der Totzone (gelber/hellblauer Rahmen) sowie den Zielrahmen (grüner Rahmen mit Label und Matching-Prozentwert) direkt in das Video. Dies dient der exakten nachträglichen Verhaltensanalyse der Regelkreise.
*   **UI-Integration:** Ein roter **Record-Button** im Dashboard startet/stoppt die Aufnahme; eine blinkende Zeitanzeige im Viewport signalisiert die laufende Erfassung.

### 3.3. Umschaltbarer Tracker-Modus (MIL vs. OBSBOT AI)
Über ein Dropdown-Menü in den Follow-Optionen kann der Benutzer bestimmen, wie die Verfolgung stattfindet:
1.  **Local (MIL):** Die Bildanalyse und Verfolgung erfolgt lokal auf dem Laptop mittels des OpenCV MIL-Trackers. Die Kamera-Korrekturbefehle werden bei Verlassen der Totzone vom Server gesendet. Dies ermöglicht vollständigen Datenzugriff und die visuelle Einzeichnung (Burn-In) der Rahmen in die Videoaufzeichnung.
2.  **OBSBOT AI (Hardware):** Das System schaltet über den VISCA-Befehl `AI_TRACKING_ON` das native, hardwarebasierte KI-Tracking der OBSBOT Tail Air ein. Die Kamera führt Bewegungen hochpräzise und latenzfrei in ihrer internen Hardware aus. Beim Beenden (oder nach Ablauf des Limits) schaltet der VISCA-Befehl `AI_TRACKING_OFF` das Tracking wieder sicher aus.

### 3.4. Einstellbare Totzone (Dead Zone) über UI-Slider
Die Totzone verhindert unruhige Mikrobewegungen der Kamera bei minimalen Schwankungen des Trackers:
*   **Live-Einstellung:** Über zwei Slider ("Totzone B" für Breite und "Totzone H" für Höhe) kann die Größe der Totzone im Dashboard angepasst werden. Die Änderungen werden sofort visuell als gelber gestrichelter Rahmen im Player dargestellt.
*   **Backend-Integration:** Beim Klick auf "Start follow" werden die Grenzen (`dead_zone_x_min`, etc.) an das Backend übertragen und steuern dynamisch die Aktivierung der Korrekturen.
*   **Zustandssynchronisierung:** Während der laufenden Verfolgung werden die Slider gesperrt und mit den aktiven Werten des Backends synchronisiert.

---

## 4. Stabilitätsverbesserungen und Bugfixes

Während des Integrationstests mit der OBSBOT Tail Air wurden zwei kritische Probleme identifiziert und erfolgreich behoben:

### 4.1. Das Einfrier-Problem bei OBSBOT AI
*   **Problem:** Nach der Aktivierung des Hardware-KI-Trackers froren die Bilder in der Web-UI ein. Auch nach dem Zurückschalten auf Local MIL blieb das Bild eingefroren.
*   **Fehlerursache A (Frontend):** In `app.js` war das Anfordern neuer Frames an das Vorhandensein einer Bounding Box gekoppelt. Da im Hardware-Modus keine Box berechnet wird, stellte das Frontend das Laden neuer Bilder ein.
*   **Fehlerursache B (Backend):** Beim Umschalten auf Hardware-AI (Senden von `AI_TRACKING_ON`) unterbricht die Kamera kurzzeitig den NDI-Stream. Dies erzeugte eine unbehandelte Ausnahme (Exception) im Python-NDI-Thread, wodurch dieser abstürzte und dauerhaft das letzte empfangene Frame (z. B. das Bild des Lüfters) auslieferte.
*   **Lösung:** 
    1.  Die Update-Schleife der UI wurde entkoppelt und lädt Snapshots unabhängig von der Bounding Box.
    2.  Die Video-Empfängerthreads (`_update_loop_ndi` und `_update_loop_rtsp` in `frame_source.py`) wurden mit robusten Try-Except-Blöcken gekapselt. Fehler bei kurzzeitigen Signalverlusten werden nun abgefangen, geloggt und die Verbindung wird automatisch neu aufgebaut.

---

## 5. Netzwerk-Inbetriebnahme und Firewall-Regeln

Für den stabilen Betrieb über Ethernet (PoE) und NDI wurden folgende Parameter erfolgreich konfiguriert:

1.  **IP-Subnetz:** Laptop und Kamera müssen sich im selben Subnetz befinden. Die feste IP der Kamera ist `192.168.2.108`. Der Ethernet-Adapter des Laptops wurde manuell auf die IP **`192.168.2.2`** (Subnetzmaske `255.255.255.0`) konfiguriert.
2.  **PoE-Verkabelung:** Stromversorgung und Datenleitung laufen über einen Gigabit-PoE-Injektor ( DATA/IN zum Laptop, PoE/OUT zum USB-zu-Ethernet-Adapter der OBSBOT Tail Air).
3.  **Firewall-Freigaben (Bitdefender):** 
    *   Der Ethernet-Adapter wurde von *Öffentlich* auf **Heim/Büro** umgestellt.
    *   Der Tarnkappenmodus (Stealth Mode) wurde für diesen Adapter **deaktiviert**.
    *   Für die Anwendung `python.exe` und `Studio Monitor` wurden explizite Regeln für eingehenden und ausgehenden Datenverkehr erstellt.

---

## 6. Testergebnisse und Codequalität

Das Projekt wird durch eine umfassende Test-Suite abgesichert, die in `tests/` hinterlegt ist:
*   **Test-Suite-Ergebnis:** **64 passed**, 0 failed.
*   **Abgedeckte Komponenten:**
    *   `test_ai_director.py`: Validierung der JSON-Struktur der GPT-4o Vision-Entscheidungen.
    *   `test_api.py`: Validierung der HTTP-Endpunkte und Mock-PTZ-Antworten.
    *   `test_follow_service.py`: Überprüfung der Totzonen-Korrekturberechnungen und des Hardware-AI-Umschaltverhaltens.
    *   `test_safety.py`: Absicherung, dass keine Steuerbefehle die Grenzwerte (Clamp) des Safety Layers überschreiten.
    *   `test_visca_packet.py`: Bitweise Überprüfung der generierten VISCA-over-IP-Binärdaten.

---

## 7. Fazit und Ausblick

Mit dem Abschluss dieses Entwicklungspfads steht ein **voll funktionsfähiges, produktionsbereites Steuerungs- und Erfassungssystem** bereit. Die saubere Modularisierung erlaubt es, die Videoerfassung und Kamerabewegungen in das Hauptprojekt *Clothing Analysator* zu integrieren. 

Durch die Resilienz-Fixes läuft der Stream auch bei Umschaltvorgängen stabil, und die live anpassbare Totzone im Frontend gibt dem Benutzer die volle Kontrolle über das ästhetische Verhalten des Kameraschwenks. Die manuelle Aufzeichnungsfunktion mit integrierten Overlays dokumentiert das KI-Verhalten lückenlos für spätere wissenschaftliche Analysen.
