# Referenzhandbuch: Ansteuerung der OBSBOT Tail Air

Dieses Referenzhandbuch dokumentiert alle programmatischen Wege zur Ansteuerung der **OBSBOT Tail Air**. Es basiert auf der offiziellen Entwickler-Spezifikation (SDK) der Kamera und den Erkenntnissen aus der Implementierung des *AI Tail Air Directors*.

## Inhalt
1. [Netzwerkkonfiguration & Grundlagen](#1-netzwerkkonfiguration--grundlagen)
2. [VISCA over IP Referenz (PTZ-Steuerung)](#2-visca-over-ip-referenz-ptz-steuerung)
3. [Offizielle REST-API Referenz (Kamera & Setup)](#3-offizielle-rest-api-referenz-kamera--setup)
4. [OSC (Open Sound Control) Referenz](#4-osc-open-sound-control-referenz)
5. [Python-Codebeispiele](#5-python-codebeispiele)

---
## 1. Netzwerkkonfiguration & Grundlagen

Die OBSBOT Tail Air wird per Ethernet (PoE) oder Wi-Fi in das Netzwerk eingebunden. Für Broadcast- und Steuerungsanwendungen wird die kabelgebundene Verbindung (PoE) über einen PoE-Injektor und den RJ45-USB-C-Adapter empfohlen.

*   **Standard-IP der Kamera:** Meist dynamisch per DHCP, bei Direktverbindung oft im Bereich `192.168.2.x` (Standard-IP laut Dokumentation: `192.168.2.108` oder `192.168.88.10`).
*   **Subnetz-Empfehlung:** Das Host-System muss sich im selben Subnetz wie die Kamera befinden (z. B. Host-IP `192.168.2.2`, Subnetzmaske `255.255.255.0`).
*   **Wichtige Ports:**
    *   `52381` (UDP): VISCA-over-IP-Port
    *   `80` (TCP): HTTP-REST-Port
    *   `554` (TCP): RTSP-Videostream-Port
    *   `13243` (UDP): OSC-Steuerungs-Port

---
## 2. VISCA over IP Referenz (PTZ-Steuerung)

VISCA over IP wird für latenzfreie Echtzeit-Schwenks und Neigebewegungen des Gimbals verwendet. Vor dem Senden von manuellen Schwenkbefehlen sollte das interne Kamera-KI-Tracking deaktiviert werden, um Konflikte zu vermeiden.

| Befehl | VISCA Hex-Payload (UDP) | Beschreibung |
| :--- | :--- | :--- |
| `AI_TRACKING_ON` | `81 01 04 7D 02 00 FF` | Aktiviert das interne Hardware-KI-Tracking |
| `AI_TRACKING_OFF` | `81 01 04 7D 02 01 FF` | Deaktiviert das interne Hardware-KI-Tracking |
| `PAN_LEFT` | `81 01 06 01 10 10 01 03 FF` | Kamera nach links drehen (Speed 16) |
| `PAN_RIGHT` | `81 01 06 01 10 10 02 03 FF` | Kamera nach rechts drehen (Speed 16) |
| `TILT_UP` | `81 01 06 01 10 10 03 01 FF` | Kamera nach oben neigen (Speed 16) |
| `TILT_DOWN` | `81 01 06 01 10 10 03 02 FF` | Kamera nach unten neigen (Speed 16) |
| `PTZ_STOP` | `81 01 06 01 00 00 03 03 FF` | Stoppt alle Schwenk- und Neigebewegungen |
| `ZOOM_IN` | `81 01 04 07 02 FF` | Kamera hineinzoomen |
| `ZOOM_OUT` | `81 01 04 07 03 FF` | Kamera herauszoomen |
| `ZOOM_STOP` | `81 01 04 07 00 FF` | Zoom stoppen |

---
## 3. Offizielle REST-API Referenz (Kamera & Setup)

Die REST-API dient zur Konfiguration der Streaming-Modi, der Videoqualität, der Bildparameter und des Audio-Eingangs.

| Methode | Endpunkt | Beschreibung |
| :--- | :--- | :--- |
| `GET` | `/ai/gesturecontrol/dynamiczoom` | Get dynamic zoom gesture function |
| `GET` | `/ai/gesturecontrol/dynamiczoomdirection` | Get dynamic zoom gesture direction |
| `GET` | `/ai/gesturecontrol/lockedtarget` | Get gesture selection feature |
| `GET` | `/ai/gesturecontrol/recording` | Get gesture recording function |
| `GET` | `/ai/gesturecontrol/zoom` | Get gesture zoom function |
| `GET` | `/ai/gesturecontrol/zoomfactor` | Get gesture zoom factor |
| `GET` | `/ai/trackspeed` | Get tracking speed |
| `GET` | `/ai/workmode` | Get AI working mode |
| `POST` | `/ai/workmode/normaltrack/targetselect` | Select tracking by clickingx and y are normalized coordinate values, ranging from (0,1).The coordinate of the top-left corner is (0.000,0.000), and the coordinate of the bottom-right corner is (1.000,1.000). |
| `GET` | `/album/filelist` | Get file list |
| `GET` | `/audio/input/agc` | Get automatic gain control configuration |
| `GET` | `/audio/input/enc` | Get noise reduction configuration |
| `GET` | `/audio/input/mute` | Get audio input source mute status |
| `GET` | `/audio/input/source` | Get audio input source |
| `GET` | `/audio/input/volume` | Get audio volume |
| `POST` | `/capture/trigger` | Capture trigger |
| `GET` | `/hdmi/output/resolution` | Get output resolution |
| `GET` | `/image/af/mode` | Get focus mode |
| `GET` | `/image/af/motorposition` | Get the focus motor position |
| `GET` | `/image/af/trackmode` | Get continuous autofocus focus tracking mode of the camera |
| `GET` | `/image/af/windowcenter` | Get the focus window center position |
| `GET` | `/image/exposure/antiflick/mode` | Get anti-flicker mode |
| `GET` | `/image/exposure/auto/compensation` | Get EVBIAS for auto exposure |
| `GET` | `/image/exposure/auto/isorange` | Get ISO upper and lower limits |
| `GET` | `/image/exposure/auto/lock` | Get AE lock |
| `GET` | `/image/exposure/auto/mode` | Get auto exposure mode |
| `GET` | `/image/exposure/manual/iso` | Get ISO in manual mode |
| `GET` | `/image/exposure/manual/shuttertime` | Get manual exposure shutter time |
| `GET` | `/image/exposure/mode` | Get exposure mode |
| `GET` | `/image/hdr/control` | Get HDR switch |
| `GET` | `/image/style/brightness` | Get brightness |
| `GET` | `/image/style/contrast` | Get contrast |
| `GET` | `/image/style/hue` | Get hue |
| `GET` | `/image/style/mode` | Get image style mode |
| `GET` | `/image/style/saturation` | Get saturation |
| `GET` | `/image/style/sharpness` | Get sharpness intensity |
| `GET` | `/image/whitebalance/config` | Get white balance parameters |
| `GET` | `/ndi-rtsp/bitrate` | Keine Beschreibung verfügbar |
| `GET` | `/ndi-rtsp/control` | Keine Beschreibung verfügbar |
| `GET` | `/ndi-rtsp/encoder` | Keine Beschreibung verfügbar |
| `GET` | `/ndi-rtsp/resolution` | Keine Beschreibung verfügbar |
| `GET` | `/ndi-rtsp/rtspurl` | Keine Beschreibung verfügbar |
| `POST` | `/ptz/gimbalcontrol` | PTZ control |
| `GET` | `/ptz/gimbalinvert` | Get reverse control |
| `GET` | `/ptz/preset` | Get preset position information |
| `POST` | `/ptz/reset` | PTZ Reset |
| `GET` | `/ptz/zoom` | Get zoom ratio |
| `GET` | `/record/bitrate` | Get recording bitrate |
| `GET` | `/record/control` | Get recording switch |
| `GET` | `/record/encoder` | Get encoder |
| `GET` | `/record/resolution` | Get resolution |
| `GET` | `/usb/mode` | Get USB mode |

### 3.1 Ausgewählte REST-Payload-Beispiele

#### NDI/RTSP Modus umschalten
*   **URL:** `PUT http://<Kamera-IP>/camera/sdk/ndi-rtsp/control`
*   **Payload:**
```json
{
  "control": "ndi"  // Optionen: "ndi", "rtsp", "off"
}
```

#### Gimbal über Achsenspeeds steuern
*   **URL:** `POST http://<Kamera-IP>/camera/sdk/ptz/gimbalcontrol`
*   **Payload:**
```json
{
  "stop": false,
  "pitch": 50,  // Neigegeschwindigkeit (-178 bis 178)
  "roll": 0,
  "yaw": 80     // Schwenkgeschwindigkeit (-178 bis 178)
}
```

#### Klick-Tracking (Zielauswahl über Bildkoordinate)
*   **URL:** `POST http://<Kamera-IP>/camera/sdk/ai/workmode/normaltrack/targetselect`
*   **Payload:**
```json
{
  "x": 0.523,  // Normalisierte X-Koordinate (0.0 bis 1.0)
  "y": 0.412   // Normalisierte Y-Koordinate (0.0 bis 1.0)
}
```

---
## 4. OSC (Open Sound Control) Referenz

OSC ist über den Port `13243` erreichbar und ermöglicht eine komfortable Integration in Steuerungs-Software wie QLab oder Custom Python-Skripte.

*   `/camera/tracking` `[int]` : 0 = Aus, 1 = Ein (KI-Tracking)
*   `/camera/zoom` `[float]` : Zoomwert steuern (-1.0 bis 1.0)
*   `/camera/gimbal/pan` `[float]` : Drehen (-1.0 bis 1.0)
*   `/camera/gimbal/tilt` `[float]` : Neigen (-1.0 bis 1.0)
*   `/camera/record` `[int]` : 0 = Stop, 1 = Start auf SD-Karte

---
## 5. Python-Codebeispiele

Komplette, lauffähige Code-Snippets finden Sie im lokalen
[Recherchebericht](Deep%20Research%20zur%20programmatischen%20Steuerung.md).
