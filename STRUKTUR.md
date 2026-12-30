# Projektstruktur

Zwei Teile: Die **Zwecktabelle** wird von Hand gepflegt, der **Baum** darunter wird erzeugt und nicht von Hand bearbeitet.

Pflege (verbindlich, `AGENTS.md` Abschnitt 1): Wer einen Ordner oder eine Datei der obersten Ebene anlegt, umbenennt oder entfernt, führt danach `python scripts/struktur_aktualisieren.py` aus und ergänzt für einen neuen Ordner die Zweckzeile. `python scripts/struktur_aktualisieren.py --pruefen` meldet Exit 1, wenn der Baum veraltet ist oder eine Zweckzeile fehlt.

## Zweck je Ordner

| Ordner | Zweck |
|---|---|
| `src/` | Quellcode |
| `tests/` | Unit- und Integrationstests |
| `docs/` | Dokumentation in den Ebenen `01_` bis `05_`, Übersicht in `docs/README.md` |
| `data/` | Daten des Programms: `runtime/` (vom Programm erzeugt), `reference/` (versioniert), `external/` (geliefert, Herkunft in `MANIFEST.md`) |
| `models/` | Lokale Modellgewichte, Quelle im README |
| `metrics/` | Messdaten nach `Messmethodik_v2.md` (`messungen.jsonl`, Berichte, `metrik_config.json`) |
| `scripts/` | Werkzeuge des Projekts: Messung, Validator, Berichtsgenerator, dieser Baum |
| `.meta/` | Notizen für den Betreiber, keine Agentenanweisung |
| `.forbidden/` | Sperrzone: kein Lesen, Schreiben, Suchen |
| `.private/` | Vertraulich: Inhalte nur nach Rückfrage |
| `.not_necessary/` | Altdaten und Rauschen, bei Suchen auslassen |
| `.agents/` | Agenten-Adapter: `skills/` |
| `app/` | AI Tail Air Director: FastAPI-App (`app.main:app`), PTZ-Backends in `ptz/`, Safety Layer, Web-UI in `static/` |
| `analysis/` | Core-Booth-Prototyp: VISCA-Kommandoprüfung |
| `config/` | Core-Booth-Prototyp: Netzwerk- und OBSBOT-Kennwerte |
| `core/` | Core-Booth-Prototyp: Paket-Platzhalter |
| `engine/` | Core-Booth-Prototyp: VISCA/UDP-Sender und RTSP-Empfänger |
| `presentation/` | Core-Booth-Prototyp: Paket-Platzhalter |
| `utils/` | Core-Booth-Prototyp: Logger, Netzwerkprüfung, Strukturskript |
| `logs/` | Laufprotokolle des Prototyps (Altbestand; neue Logs nach `data/runtime/logs/`) |
| `snapshots/` | Kamerabilder des Prototyps (Altbestand; neu nach `data/runtime/snapshots/`) |
| `meine_jsons/` | Beispiel-JSONs (Warenkorb, Nutzerprofil) |
| `.vs/` | Visual-Studio-Cache, per `.gitignore` ausgeschlossen |

## Baum

Datenordner zeigen nur Unterordner und README/INDEX/MANIFEST. Weitere Ordner so zusammenfassen: eine eigene Zeile `<!-- baum:zusammenfassen: pfad/a, pfad/b -->` am Zeilenanfang über dem Baum einfügen (Pfade relativ zum Projekt, durch Komma getrennt).

<!-- baum:zusammenfassen: docs/dokumentation, .vs -->
<!-- baum:start -->
```text
./
├── .agents/
│   └── skills/
├── .forbidden/  [Sperrzone, nicht aufgelistet]
├── .meta/
│   └── GOVERNANCE_NOTES.md
├── .not_necessary/  [nur Ordner und README/INDEX/MANIFEST]
│   └── docs_pitch_duplicate/
├── .private/  [vertraulich, Inhalt nicht aufgelistet]
├── .vs/  [nur Ordner und README/INDEX/MANIFEST]
│   ├── core_boot/
│   │   └── CopilotIndices/
│   │       └── 18.6.39603.9996/
│   └── core_boot.slnx/
│       ├── FileContentIndex/
│       └── v18/
├── analysis/
│   ├── __init__.py
│   └── command_validator.py
├── app/
│   ├── ptz/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── command_map.py
│   │   ├── dry_run.py
│   │   ├── factory.py
│   │   ├── mock.py
│   │   ├── obsbot_tail_air.py
│   │   └── visca_packet.py
│   ├── static/
│   │   ├── app.js
│   │   ├── index.html
│   │   └── styles.css
│   ├── __init__.py
│   ├── ai_director.py
│   ├── command_mapper.py
│   ├── config.py
│   ├── follow_service.py
│   ├── frame_source.py
│   ├── main.py
│   ├── models.py
│   ├── obsbot_rest.py
│   ├── proposal_store.py
│   ├── safety.py
│   └── vision_director.py
├── config/
│   ├── __init__.py
│   ├── network_config.py
│   └── obsbot_specs.py
├── core/
│   └── __init__.py
├── data/
│   ├── external/  [nur Ordner und README/INDEX/MANIFEST]
│   │   ├── MANIFEST.md
│   │   └── README.md
│   ├── reference/
│   │   └── README.md
│   ├── runtime/  [nur Ordner und README/INDEX/MANIFEST]
│   │   ├── captures/
│   │   ├── logs/
│   │   ├── recordings/
│   │   ├── snapshots/
│   │   └── README.md
│   └── README.md
├── docs/
│   ├── 01_Projektdokumentation/
│   │   ├── 01_Initialisierung/
│   │   ├── 02_Planung/
│   │   │   ├── 2026-12-14_Mitteilung_an_Codex.md
│   │   │   ├── 2026-12-27_Mitteilung_Nachruestung_v10_4_Sicherheitsbefunde.md
│   │   │   ├── 2026-12-28_Mitteilung_Git_Wiederherstellung.md
│   │   │   └── 2026-12-28_Mitteilung_Nachruestung_v10_5_Metrikgenerator.md
│   │   ├── 03_Controlling/
│   │   │   ├── 2026-12-15_Codex_CBOT_Sitzungsbericht_p6_su1_r01.md
│   │   │   └── Projektbericht_2026-12-15.md
│   │   ├── 04_Abschluss/
│   │   └── README.md
│   ├── 02_Anforderungsdokumentation/
│   │   ├── 01_Lastenheft_Pflichtenheft/
│   │   │   └── Funktions_und_Sicherheitsanforderungen.md
│   │   ├── 02_Fachkonzept_Features/
│   │   ├── 03_UI_UX_Designs/
│   │   └── README.md
│   ├── 03_Technische_Systemdokumentation/
│   │   ├── 01_Architektur_Design/
│   │   │   ├── ai_tail_air_director_status.md
│   │   │   ├── ai_tail_air_director_umsetzungsbericht.md
│   │   │   ├── ai_tail_air_director_umsetzungsbericht_final.md
│   │   │   ├── Aktuelle Core-Booth Implementierungs  Dokumentation.docx
│   │   │   ├── Aktuelle Core-Booth Implementierungs  Dokumentation.pdf
│   │   │   ├── bericht_ai_tail_air_director.docx
│   │   │   ├── bericht_ai_tail_air_director.md
│   │   │   ├── Core_Booth_Architektonische_Cross_Reference_Analyse.md
│   │   │   ├── Deep Research zur programmatischen Steuerung und Video-Integration der OBSBOT Tail Air mit Python.docx
│   │   │   ├── Deep Research zur programmatischen Steuerung und Video-Integration der OBSBOT Tail Air mit Python.md
│   │   │   ├── Deep Research zur programmatischen Steuerung und Video-Integration der OBSBOT Tail Air mit Python.pdf
│   │   │   ├── Deep Research zur programmatischen Steuerung.md
│   │   │   ├── Fachbericht_OBSBOT_Tail_Air_Python_Steuerung_Videointegration.docx
│   │   │   ├── Fachbericht_OBSBOT_Tail_Air_Python_Steuerung_Videointegration.pdf
│   │   │   ├── gesamtzusammenfassung_und_systemanalyse.md
│   │   │   ├── LLM-Implementation-Briefing v0.1.docx
│   │   │   ├── LLM-Implementation-Briefing v0.1.md
│   │   │   ├── LLM-Implementation-Briefing v0.1.pdf
│   │   │   ├── obsbot_tail_air_ansteuerung_referenz.md
│   │   │   └── Systemarchitektur.md
│   │   ├── 02_Datenbank/
│   │   ├── 03_API_Schnittstellen/
│   │   │   └── API_Referenz.md
│   │   ├── 04_Deployment_Betrieb/
│   │   │   └── Betrieb_und_Konfiguration.md
│   │   ├── 05_Testdokumentation/
│   │   │   └── Teststrategie.md
│   │   ├── 06_Sicherheit/
│   │   │   └── Sicherheitsbefunde.md
│   │   └── README.md
│   ├── 04_Benutzerdokumentation/
│   │   ├── 01_Handbuecher/
│   │   │   └── Bedienhandbuch_AI_Tail_Air_Director.md
│   │   ├── 02_Support_Troubleshooting/
│   │   │   └── Support_und_Fehlerbehebung.md
│   │   ├── 03_Release_Notes/
│   │   └── README.md
│   ├── 05_Referenzmaterial_Extern/  [nur Ordner und README/INDEX/MANIFEST]
│   │   ├── buecher/
│   │   ├── datenblaetter/
│   │   │   ├── obsbot_center_sdk_libdev_v2_1_0_8/
│   │   │   │   ├── __MACOSX/
│   │   │   │   │   └── libdev_v2.1.0_8/
│   │   │   │   │       ├── include/
│   │   │   │   │       │   ├── dev/
│   │   │   │   │       │   └── util/
│   │   │   │   │       ├── linux/
│   │   │   │   │       │   ├── arm64-release/
│   │   │   │   │       │   └── x86_64-release/
│   │   │   │   │       ├── macos/
│   │   │   │   │       │   ├── arm64-release/
│   │   │   │   │       │   └── x86_64-release/
│   │   │   │   │       ├── OBSBOT_Sample/
│   │   │   │   │       └── windows/
│   │   │   │   │           ├── win64-debug/
│   │   │   │   │           └── win64-release/
│   │   │   │   └── libdev_v2.1.0_8/
│   │   │   │       ├── include/
│   │   │   │       │   ├── dev/
│   │   │   │       │   └── util/
│   │   │   │       ├── linux/
│   │   │   │       │   ├── arm64-release/
│   │   │   │       │   └── x86_64-release/
│   │   │   │       ├── macos/
│   │   │   │       │   ├── arm64-release/
│   │   │   │       │   └── x86_64-release/
│   │   │   │       ├── OBSBOT_Sample/
│   │   │   │       └── windows/
│   │   │   │           ├── win64-debug/
│   │   │   │           └── win64-release/
│   │   │   └── obsbot_tail_air_sdk/
│   │   │       └── extracted/
│   │   ├── papers_normen/
│   │   ├── INDEX.md
│   │   └── README.md
│   ├── adr/
│   │   └── 0001-ai-tail-air-director-parallelpfad.md
│   ├── books_paper/
│   ├── dokumentation/  [nur Ordner und README/INDEX/MANIFEST]
│   │   ├── gesamtprojekt_Architektur_core_boot/
│   │   ├── implmentierung_Clothing_Analysator_v1_1/
│   │   │   └── Patch_v_1/
│   │   │       ├── Clothing_Analysator_Kernpaket_v1_1_mit_Kurzhinweisen/
│   │   │       └── Outputs_clothing_analysator/
│   │   ├── implmentierung_Kommunikationsschicht_Hardware/
│   │   ├── KnowLedgeTree_Bekleidungsklassifikation/
│   │   └── recherche/
│   ├── specs/
│   │   ├── SDK fuer OBSBOT Center/
│   │   └── Tail Air SDK File/
│   └── README.md
├── engine/
│   ├── __init__.py
│   ├── rtsp_receiver.py
│   └── udp_sender.py
├── logs/
│   └── core_booth_2026-06-17.log
├── meine_jsons/
│   ├── shopping_cart.json
│   └── user_profile.json
├── metrics/  [nur Ordner und README/INDEX/MANIFEST]
│   └── metrik_config.json
├── models/  [nur Ordner und README/INDEX/MANIFEST]
│   └── README.md
├── presentation/
│   └── __init__.py
├── scripts/
│   ├── hook_messung.py
│   ├── metrics_protokoll_generieren.py
│   ├── metrics_validieren.py
│   ├── struktur_aktualisieren.py
│   ├── test_buendelung.py
│   └── test_hook_messung.py
├── snapshots/
│   ├── .gitkeep
│   └── latest_snapshot.jpg
├── src/
├── tests/
│   ├── test_ai_director.py
│   ├── test_api.py
│   ├── test_follow_service.py
│   ├── test_frame_api.py
│   ├── test_mock_ptz.py
│   ├── test_obsbot_controller.py
│   ├── test_obsbot_rest.py
│   ├── test_proposal_store.py
│   ├── test_safety.py
│   ├── test_visca_packet.py
│   └── test_vision_director.py
├── utils/
│   ├── __init__.py
│   ├── create_core_booth_structure.py
│   ├── logger.py
│   └── network_checker.py
├── .env.example
├── .gitignore
├── AGENTS.md
├── CHANGELOG.md
├── main.py
├── Messmethodik_v2.md
├── netzwerk_infos.txt
├── openai_cost_log.csv
├── pyproject.toml
├── README.md
├── requirements.txt
└── STRUKTUR.md
```
<!-- baum:ende -->
