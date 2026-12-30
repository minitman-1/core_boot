# Deep Research zur programmatischen Steuerung und Video-Integration der OBSBOT Tail Air mit Python

## Kurzfazit

Für eigene Python-Anwendungen ist die OBSBOT Tail Air derzeit über mindestens vier technisch relevante Wege nutzbar: erstens über **VISCA over IP** für klassisches PTZ, zweitens über **OBSBOT OSC** für viele Tail-Air-spezifische Funktionen wie AI-Mode, Tracking-Speed, Presets und Gimbal-Steuerung, drittens über eine **lokale Web-UI bzw. einen lokalen HTTP-Stack**, der durch offizielle Tail-Air-Web-UI-Hinweise und durch die offizielle SDK-Dokumentation zumindest indirekt nachweisbar ist, und viertens über **RTSP, SRT und NDI** für den Video-Transport. Für Python ist der robusteste Shortlist-Ansatz in der Praxis meist: **RTSP für Video + VISCA oder OSC für Steuerung**, und das offizielle SDK sollte man zusätzlich über die OBSBOT-Inquiry-Seite anfordern, wenn man die lokale HTTP/API-Schicht belastbar dokumentieren will. citeturn46search9turn27view0turn47search0turn35search2turn35search3turn46search18turn37search0turn15search3

Der wichtigste Vorbehalt ist der SDK-Zugang: OBSBOT bietet öffentlich ein zentrales SDK-Portal an, das **Windows, macOS und Linux** nennt, aber in den öffentlich indexierten Snippets keinen frei sichtbaren, anonymen **Tail-Air-Windows-Direktdownload** zeigt; stattdessen ist der Zugang als **Inquiry/Anfrageprozess** organisiert. Parallel existiert eine reguläre Tail-Air-Download-Seite für Firmware und OBSBOT-Software. citeturn35search2turn35search3turn34search1turn35search1turn34search6

## Quellen, Downloads und SDKs

Die wichtigsten **offiziellen Einstiegspunkte** sind diese URLs:

- **SDK-Portal und Anmeldeseite**: `https://www.obsbot.com/sdk` — OBSBOT bewirbt hier SDK-Zugänge für OBSBOT Center, Tail 2, Tail Air Linux und allgemeine Produkte; die Seite nennt Unterstützung für Linux, Windows und macOS und markiert den Zugang als **Inquiry** statt als offen sichtbaren Direktdownload. citeturn35search2turn35search3turn34search1
- **Tail-Air-Downloadseite**: `https://www.obsbot.com/download/obsbot-tail-air` — offizielle Produkt-Downloadseite für Firmware und zugehörige Software; die Suchindizes zeigen außerdem Windows- und macOS-Systemvoraussetzungen. citeturn34search6turn35search1
- **Globales Download Center**: `https://www.obsbot.com/download` — zentrales OBSBOT-Downloadportal. citeturn34search3turn35search0
- **Tail-Air-Supportseite**: `https://www.obsbot.com/support/obsbot-tail-air` — Einstieg in Tail-Air-Support und App-Downloads. citeturn35search18
- **Offizielle VISCA-over-IP-Doku**: `https://www.obsbot.com/explore/obsbot-tail-air/visca-over-ip` — offizielle Tail-Series-VISCA-Seite; der öffentlich sichtbare Snippet bestätigt ausdrücklich, dass **Tail Air nur VISCA over IP** unterstützt. citeturn46search9turn33search1
- **Offizielle OSC-Doku**: `https://www.obsbot.com/explore/obsbot-center/osc` — OBSBOT beschreibt hier sein OSC-Protokoll; laut offizieller Hilfe gilt es für OBSBOT Center sowie direkt für **Tail 2 und Tail Air**, und auf der Seite werden herunterladbare TCP/UDP-Command-Dokumente angekündigt. citeturn38search0turn27view0
- **Offizieller RTSP-Guide**: `https://www.obsbot.com/explore/obsbot-tail-air/rtsp-mode` — RTSP wird im offiziellen Guide über die App aktiviert; die exakte Stream-Adresse soll danach in **More Settings / About Device** angezeigt werden. citeturn46search18turn18search0turn18search19
- **Offizieller SRT-Guide**: `https://www.obsbot.com/explore/obsbot-tail-air/srt-protocol` — Tail Air unterstützt laut OBSBOT **Caller** und **Listener** Mode. citeturn37search0turn15search2
- **Offizieller NDI-Guide**: `https://www.obsbot.com/explore/obsbot-tail-air/use-ndi-with-obsbot-tail-air` — offizieller NDI-Leitfaden für Tail Air. citeturn15search9
- **Offizieller Tail-Air-Web-UI-Hinweis**: `https://www.obsbot.com/explore/obsbot-tail-air/multicast-ndi-streams-with-obsbot-tail-air` — hier weist OBSBOT für Tail Air ausdrücklich auf den Zugriff auf die **Web UI** hin. citeturn47search0
- **Offizielles Stream-Deck-Tutorial**: `https://www.obsbot.com/explore/obsbot-tail-air/elgato-stream-deck` — nützlich, wenn Sie Hardware-Buttons mit Tail Air kombinieren wollen. citeturn46search12

Für **offene Repositories und Drittwerkzeuge** sind derzeit vor allem diese Fundstellen relevant:

- **Bitfocus Companion OBSBOT OSC Modul**: `https://github.com/bitfocus/companion-module-obsbot-osc` — aktuelles natives Companion-Modul; die zugehörige Hilfe nennt direkte IP-Verbindung zu Tail Air/Tail 2 und Actions für AI-Mode, Tracking-Speed, Presets, Gimbal und Bildparameter. citeturn24search1turn27view0
- **Bitfocus Verbindungsseite**: `https://bitfocus.io/connections/obsbot-osc` — Produktseite für das Companion-Modul. citeturn24search2turn45search5
- **VISCA-IP-Controller**: `https://github.com/misterhay/VISCA-IP-Controller` — Python-Projekt speziell für VISCA over IP; installierbar als `visca-over-ip`. citeturn29view0
- **ViscaOverIP**: `https://github.com/Electronics/ViscaOverIP` — weiteres Python-Tool für VISCA over IP. citeturn29view1
- **Pysca**: `https://github.com/sinhote/pysca` — reine Python-Implementierung des VISCA-Protokolls; historisch seriell orientiert, aber gut als Protokoll-Referenz. citeturn29view2
- **OBSBOT Control for Linux**: `https://github.com/aaronsb/obsbot-camera-control` — sehr nützlich, weil das Projekt ein beiliegendes `sdk/`-Verzeichnis mit **closed-source library + headers** erwähnt und in seiner Kompatibilitätsliste ausdrücklich auch **Tail Air** im OBSBOT-SDK nennt. citeturn28view0
- **OBS VISCA Control**: `https://github.com/vwout/obs-visca-control` — OBS-Studio-Plugin für VISCA over IP, praktisch für OBS-basierte Setups. citeturn43search12

Ein frei indexiertes, offiziell auf OBSBOT gehostetes **Tail-Air-Web-API-Dokument** im Stil einer öffentlichen OpenAPI-/Swagger-URL konnte ich in den zugänglichen Suchtreffern nicht nachweisen. Die belastbarsten öffentlichen Hinweise auf eine REST-Schicht sind derzeit das offizielle SDK-Portal sowie eine öffentlich gespiderte gespiegelte Tail-Air-REST-Dokumentation auf Scribd, die Pfade und HTTP-Statuscodes zeigt. Für produktive Entwicklung sollten Sie deshalb das offizielle SDK über die Inquiry-Seite anfordern und die enthaltene Doku lokal archivieren. citeturn35search2turn35search3turn33search19turn30search6

## Steuerung über VISCA, OSC und HTTP

**VISCA over UDP/IP.** Offiziell ist klar, dass **Tail Air VISCA over IP** unterstützt und — anders als Tail 2 — **kein VISCA over UART** anbietet. In praktischen Integrationen mit dem OBS-PTZ-Plugin und in Aximmetry-Setups wird Tail Air auf **Port 52381** gesteuert; dieselben Praxisberichte betonen, dass der Tail Air im Feld mit **UDP** funktioniert. Das ist kein direkt von OBSBOT sichtbarer Port-Snippet, aber es ist öffentlich mehrfach praktisch bestätigt und konsistent mit gängigen Sony-VISCA-over-IP-Setups. citeturn46search9turn8view2turn8view1

Für die eigentlichen Hex-Kommandos kann man sich auf den standardisierten VISCA-Befehlssatz stützen. Öffentliche VISCA-Referenzen zeigen unter anderem: **Pan Right** `81 01 06 01 VV WW 02 03 FF`, **Pan/Tilt Stop** `81 01 06 01 VV WW 03 03 FF`, **Zoom Tele variabel** `81 01 04 07 2p FF`, **Zoom Stop** `81 01 04 07 00 FF`. Dabei steht `VV` für Pan-Geschwindigkeit von `0x01` bis `0x18`, `WW` für Tilt-Geschwindigkeit von `0x01` bis `0x14`, und `p` für Zoom-Speed `0–7`. Das Byte `81` ist die übliche Kameraadressierung für Gerät 1, und VISCA-Kommandos enden auf `FF`. Sony dokumentiert zudem das ACK-/Completion-Modell für VISCA-Kommandos allgemein. citeturn13view0turn13view1turn13view3turn14view1turn11search0turn40view1turn40view2

Für **AI-Tracking an/aus** taucht in öffentlich sichtbaren Tail-Air-Community-Referenzen wiederholt dieselbe Hex-Paarung auf: **Auto-Tracking On** `81 0A 54 02 FF` und **Auto-Tracking Off** `81 0A 54 03 FF`. Diese Werte sind nützlich, aber ich würde sie bewusst als **community-validierten Tail-Air-Befund** und nicht als von OBSBOT frei lesbar veröffentlichte Primärdokumentation behandeln. Genau für solche Tail-Air-spezifischen AI-Funktionen ist OSC oder das offizielle SDK häufig der stabilere Weg. citeturn49search0turn49search2turn24search0turn27view0

**OBSBOT OSC.** Dieser Weg ist für Tail Air besonders attraktiv, weil OBSBOT OSC offiziell für Tail Air dokumentiert und von Bitfocus bereits als natives Modul umgesetzt ist. Die offizielle Companion-Hilfe listet für Tail Air und Tail Series direkt Actions wie **Set AI Mode**, **Set Tracking Speed**, **Start/Stop Recording**, **Take Snapshot**, **Trigger Preset**, **Gimbal Move/Stop**, **Zoom Level/Speed** und mehrere Bildparameter auf. Wenn Sie nicht nur klassisches PTZ, sondern wirklich die Tail-Air-spezifischen AI-Funktionen brauchen, ist OSC in der Praxis oft ergonomischer als VISCA. citeturn27view0turn38search0

**Lokale HTTP/JSON-API und Web UI.** Die wichtigste offizielle Erkenntnis hier ist: Tail Air hat heute nachweisbar eine **Web UI**. OBSBOT verweist in einem Tail-Air-NDI-Multicast-Guide explizit darauf, die **Web UI** zu öffnen; eine Firmware-News nennt RTSP-Schalten über **IP Video Stream in Web UI**; eine weitere News nennt Login in der Web UI mit den Default-Credentials **Admin / Admin**. Das ist starker Beleg dafür, dass auf dem Gerät ein lokaler HTTP-basierter Web-Stack läuft. citeturn47search0turn47search3turn47search5

Zusätzlich bewirbt OBSBOT auf der SDK-Seite für Tail Air Funktionsgruppen wie **PTZ Reset, Preset Position, FOV, Image, HDR, Focus, Exposure, View and Gimbal, NDI/RTSP, HDMI Output, UVC Mode** und mehr. Die öffentlich gespiderte gespiegelte REST-Spezifikation für Tail Air zeigt Pfade wie **`/ptz/reset`**, **`/ptz/gimbalcontrol`** und **`/ptz/gimbalinvert`** sowie typische HTTP-Antworten `200`, `401`, `404` und `500`. In einem Tail-Air-Beispiel aus der Community wird außerdem ein vollständiger Pfad **`/camera/sdk/ptz/reset`** verwendet. Zusammengenommen spricht das sehr stark für eine lokale REST-/HTTP-Struktur der Form `http://<ip>/camera/sdk/<gruppe>/<aktion>` oder semantisch äquivalenten relativen Pfaden, auch wenn die frei sichtbaren öffentlichen Snippets den globalen Base Path nicht komplett zeigen. citeturn30search1turn33search19turn30search6turn32search0

Wichtig für die Fehlersuche ist die **Port-Verwechslungsgefahr**. Ein öffentliches Tail-Air-SDK-Beispiel probiert `http://<ip>:16284/camera/sdk/ptz/reset` und scheitert mit `ECONNREFUSED`; im selben Thread weist ein Nutzer darauf hin, dass `16284` hier wohl nicht der richtige HTTP-Port ist und dass für ihn die Geräte-Weboberfläche über die RTSP-/Geräte-IP mit **Port 80** funktionierte. Parallel taucht `16284` in der OBSBOT-OSC-Praxis als Command-Port für OBSBOT Center auf. Für eigene Tests würde ich deshalb die lokale **Web-UI-Adresse des Geräts** als ersten HTTP-Kandidaten nehmen und **16284 nicht mit der Geräte-REST-API verwechseln**. citeturn32search0turn32search5turn47search5

## Video-Stream-Integration

**RTSP.** Offiziell wird RTSP auf Tail Air in der App aktiviert; danach soll man unter **More Settings / About Device** die **RTSP Information** bzw. Stream-Adresse auslesen. Das Handbuch bestätigt ebenfalls, dass „About Device“ RTSP-Informationen, Netzwerkkonfiguration und Firmware-Version anzeigt. Gleichzeitig dokumentiert das Handbuch, dass nach Aktivierung des **RTSP Mode** andere Ausgabewege wie **UVC, NDI und Live-Streaming** nicht mehr verfügbar sind. Für Ihre Softwarearchitektur ist das wichtig: Die Tail Air ist nicht dafür gedacht, beliebig viele Ausgangsmodi parallel aktiv zu halten. citeturn46search18turn18search0turn17view2turn17view3turn42view0

Eine öffentlich frei lesbare, offiziell von OBSBOT ausgeschriebene feste Tail-Air-URL wie `rtsp://<ip>:554/live/0` konnte ich in den zugänglichen offiziellen Snippets **nicht** verifizieren. OBSBOTs öffentliche Anleitung verweist stattdessen darauf, die **gerätespezifische RTSP-Adresse direkt aus About Device** zu kopieren. Für Python-Implementierungen sollten Sie daher **die in der App angezeigte exakte URL als Source of Truth** behandeln und Beispielpfade wie `/live`, `/stream` oder `/live/0` nur als Fallback-Hypothesen für Testzwecke nutzen, nicht als dokumentierte Tail-Air-Konstante. citeturn20search3turn18search19turn46search18

**SRT.** OBSBOT dokumentiert Tail Air offiziell mit **Caller Mode** und **Listener Mode**. Die offizielle SRT-Doku sagt außerdem ausdrücklich, dass bei aktiviertem **SRT** die Modi **UVC, RTSP, NDI und Live Stream** nicht verfügbar sind. Auch hier gilt also: SRT ist ein alternativer Transportmodus, keine Zusatzoption parallel zu RTSP/NDI. Die in den öffentlich sichtbaren Tail-Air-Snippets zugänglichen OBSBOT-Seiten beschreiben die Konfiguration vor allem über die App-Oberfläche; ein festes, von OBSBOT frei sichtbar publiziertes Tail-Air-SRT-URI-Schema konnte ich aus den öffentlichen Snippets nicht belastbar extrahieren. citeturn37search0turn15search2turn16search10turn16search21

**NDI.** OBSBOT dokumentiert Tail Air offiziell für **NDI|HX, NDI|HX2 und NDI|HX3**. Zusätzlich ist Tail Air heute laut offizieller Anleitung auch über **Web UI** für **NDI-Multicast** konfigurierbar. NDI arbeitet discovery-basiert; es gibt deshalb typischerweise **keine RTSP-artige Abruf-URL**, sondern einen über NDI-Tools oder kompatible Switcher/Controller sichtbaren Netzwerk-Source-Namen. Tail Air unterstützt laut offizieller FAQ mit NDI|HX3 auch Steuerung über kompatible NDI-Controller/Switcher. citeturn15search3turn47search0turn15search16

**Python-seitig** ist der geradlinigste und portabelste Weg heute meist **RTSP + OpenCV oder PyAV**. Python selbst bringt mit `socket` die nötigen Low-Level-Netzwerkprimitiven mit; `requests` ist das etablierte HTTP-Werkzeug; und **PyAV** ist eine Python-Bindung für FFmpeg mit direktem Zugriff auf Container, Streams, Packets, Codecs und Frames. Wenn Sie vor allem „Frames rein, CV-Logik drauf“ wollen, ist OpenCV der einfache Einstieg; wenn Sie Timestamps, Decoderoptionen und Bufferverhalten genauer steuern wollen, ist PyAV meistens die sauberere Basis. citeturn48search3turn48search2turn48search5turn48search16turn48search18

## Praktische Python-Beispiele

**A) VISCA-Befehle per UDP senden.** Das folgende Beispiel nutzt den in Tail-Air-Integrationen praktisch bestätigten UDP-Port **52381** sowie Standard-VISCA-Kommandos für Pan Right und Stop und die community-validierte Tail-Air-Sequenz für **Tracking Off**. Wenn Ihre Kamera auf rohe VISCA-Bytes nicht reagiert, ist die wahrscheinlichste Ursache, dass Ihre Firmware/Toolchain ein vollständiges Sony-VISCA-over-IP-Enveloping erwartet; dann lohnt sich ein Test mit einer dedizierten Library wie `visca-over-ip`. citeturn8view2turn13view1turn14view1turn49search0turn29view0

```python
import socket
import time
from typing import Optional

CAMERA_IP = "192.168.1.50"
VISCA_PORT = 52381

def send_visca_udp(hex_command: str,
                   ip: str = CAMERA_IP,
                   port: int = VISCA_PORT,
                   timeout_s: float = 0.3) -> Optional[bytes]:
    """
    Sendet rohe VISCA-Bytes per UDP an die Kamera.
    Gibt eine Antwort zurück, falls die Kamera/der Stack eine UDP-Antwort liefert.
    """
    payload = bytes.fromhex(hex_command.replace(" ", ""))

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(timeout_s)
        sock.sendto(payload, (ip, port))
        try:
            data, _addr = sock.recvfrom(1024)
            return data
        except socket.timeout:
            return None

# Tail-Air-spezifisch, community-validiert:
TRACKING_OFF = "81 0A 54 03 FF"

# Standard-VISCA:
# Pan Right: VV=Pan-Speed, WW=Tilt-Speed
PAN_RIGHT_MEDIUM = "81 01 06 01 08 08 02 03 FF"
PT_STOP = "81 01 06 01 08 08 03 03 FF"

if __name__ == "__main__":
    print("Tracking off:", send_visca_udp(TRACKING_OFF))
    print("Pan right:", send_visca_udp(PAN_RIGHT_MEDIUM))
    time.sleep(0.5)
    print("Stop:", send_visca_udp(PT_STOP))
```

**B) RTSP-Stream mit OpenCV empfangen.** Wichtig ist hier vor allem: Verwenden Sie **die exakte RTSP-Adresse aus Tail Air → About Device**. OBSBOT selbst verweist auf genau diesen Weg, statt einen allgemein gültigen Tail-Air-Pfad öffentlich auszuschreiben. citeturn46search18turn18search19turn17view3

```python
import cv2

# Die URL hier bitte NICHT blind übernehmen:
# Ersetzen Sie sie durch die exakte RTSP-Adresse aus "About Device".
RTSP_URL = "rtsp://192.168.1.50:554/live"

cap = cv2.VideoCapture(RTSP_URL, cv2.CAP_FFMPEG)

if not cap.isOpened():
    raise RuntimeError(f"RTSP-Stream konnte nicht geöffnet werden: {RTSP_URL}")

try:
    while True:
        ok, frame = cap.read()
        if not ok:
            print("Frame konnte nicht gelesen werden.")
            break

        cv2.imshow("OBSBOT Tail Air RTSP", frame)

        # ESC beendet
        if cv2.waitKey(1) & 0xFF == 27:
            break
finally:
    cap.release()
    cv2.destroyAllWindows()
```

OpenCV ist für den Einstieg der einfachste Weg; die zugängliche Python-Doku beschreibt `VideoCapture` als Standardzugang für Videoquellen, und die Tail-Air-RTSP-Doku liefert die notwendige Geräte-URL. citeturn48search18turn46search18

**Optional: dieselbe Aufgabe mit PyAV**, wenn Sie mehr Kontrolle über FFmpeg-Optionen und Timestamping brauchen. PyAV dokumentiert `av.open(...)` als zentralen Einstiegspunkt und beschreibt den direkten Zugriff auf Streams, Packets und Frames. citeturn48search5turn48search16

```python
import av

RTSP_URL = "rtsp://192.168.1.50:554/live"

container = av.open(
    RTSP_URL,
    mode="r",
    options={
        "rtsp_transport": "tcp",   # oft robuster als UDP über schwache Netze
        "fflags": "nobuffer",      # reduziert Latenz in manchen Setups
    },
)

video_stream = container.streams.best("video")

for frame in container.decode(video_stream):
    image_bgr = frame.to_ndarray(format="bgr24")
    # Hier: OpenCV / NumPy / eigene CV-Pipeline anschließen
    print(image_bgr.shape)
```

**C) Beispiel-Request an die HTTP-API.** Öffentliche Tail-Air-Quellen zeigen für denselben Funktionsraum sowohl relative Pfade wie `/ptz/reset` als auch einen kompletten Kandidatenpfad `/camera/sdk/ptz/reset`. Außerdem deutet alles darauf hin, dass Sie über die Geräte-Weboberfläche arbeiten sollten, nicht über OBSBOT-Center-OSC-Ports wie `16284`. Darum ist ein Fallback-Test gegen mehrere Pfade in der Praxis sinnvoll. citeturn30search6turn32search0turn47search5

```python
import requests
from typing import Iterable

DEVICE_BASES: Iterable[str] = [
    "http://192.168.1.50",        # zuerst Standard-Webport testen
    "http://192.168.1.50:80",
]

CANDIDATE_PATHS = [
    "/camera/sdk/ptz/reset",
    "/ptz/reset",
]

def try_ptz_reset():
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})

    for base in DEVICE_BASES:
        for path in CANDIDATE_PATHS:
            url = f"{base}{path}"
            try:
                resp = session.post(url, json={}, timeout=3)
                print(url, "->", resp.status_code, resp.text[:300])
            except requests.RequestException as exc:
                print(url, "-> FEHLER:", exc)

if __name__ == "__main__":
    try_ptz_reset()
```

Wenn Sie dabei `401 Unauthorized` sehen, passt das zu der öffentlich sichtbaren SDK-Spezifikation. Dann brauchen Sie sehr wahrscheinlich den **Login-Flow der lokalen Web UI** oder die vollständige offizielle SDK-Doku, weil die frei indexierten Quellen den Auth-Endpunkt nicht zeigen. citeturn30search6turn47search5turn47search2

## Bewertung und Empfehlung

Für ein **eigenes Python-Projekt** würde ich die Tail Air heute in drei Ebenen kapseln. **Ebene eins**: RTSP als primärer Videoeingang, weil OBSBOT ihn offiziell dokumentiert und weil Tail Air die exakte Adresse selbst in der Geräteoberfläche anzeigt. **Ebene zwei**: VISCA over IP für robustes Basal-PTZ, wenn Sie mit festen Hex-Sequenzen und klaren Bewegungsbefehlen arbeiten wollen. **Ebene drei**: OBSBOT OSC oder das offizielle SDK für Tail-Air-spezifische AI-Funktionen, Presets, Tracking-Speed und feinere Gerätesteuerung. Diese Aufteilung minimiert das Risiko, dass Sie sich zu früh von der nur teilweise öffentlich sichtbaren HTTP-Schicht abhängig machen. citeturn46search18turn46search9turn27view0turn35search2turn35search3

Der **offene Punkt** ist nicht, ob eine lokale HTTP/Web-UI-Schicht existiert — dafür gibt es inzwischen genug offizielle Indizien —, sondern **wie vollständig und stabil die frei zugängliche Dokumentation dieser Schicht ist**. Die öffentlich sichtbaren Hinweise reichen, um von einer lokalen Web-UI, einer REST-artigen Struktur und Tail-Air-seitiger HTTP-Steuerbarkeit auszugehen; sie reichen aber noch nicht, um ohne das offizielle SDK eine belastbare, versionsstabile API-Abdeckung zu garantieren. Wenn Sie ein internes Tool, einen Prototyp oder ein Labor-Setup bauen, können Sie sofort mit RTSP + VISCA/OSC starten. Wenn Sie dagegen eine **produktive, wartbare Integration** bauen wollen, ist der nächste zwingende Schritt die Beschaffung des offiziellen SDK-Pakets über `https://www.obsbot.com/sdk` und das lokale Mitschneiden der Web-UI-/SDK-Aufrufe gegen Ihre eigene Kamera-Firmware. citeturn47search0turn47search3turn33search19turn35search2turn35search3

[Marker: Deep Research OBSBOT Tail Air Python-Integration - 15. Juni 2026 - 001]