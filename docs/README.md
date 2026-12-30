# 📂 docs (Dokumentation des Projekts)

Die gesamte Dokumentation liegt hier und nicht im Projekt-Root. Die Nummerierung 01_ bis 05_ bleibt bewusst erhalten, damit Querverweise stabil und die Reihenfolge lesbar bleiben.

| Ordner | Inhalt | Zielgruppe |
|---|---|---|
| `01_Projektdokumentation/` | Organisation, Planung, Controlling, Abschluss | Management |
| `02_Anforderungsdokumentation/` | Was die Software tun muss | Fachbereich, Entwicklung |
| `03_Technische_Systemdokumentation/` | Wie die Software gebaut ist und betrieben wird | Entwickler, DevOps |
| `04_Benutzerdokumentation/` | Bedienung, Support, Release Notes | Anwender |
| `05_Referenzmaterial_Extern/` | Fremdes Lesematerial (Ebooks, Datenblätter, Papers, Normen) | alle, bei Bedarf |

### Abgrenzung zu `data/`
* `docs/` = Lesematerial für Menschen und Agenten.
* `data/` = Material, das das Programm verarbeitet oder erzeugt.

Beispiel: Ein Kamera-Datenblatt (PDF) gehört nach `docs/05_Referenzmaterial_Extern/datenblaetter/`, eine gelieferte Messreihe (CSV) nach `data/external/`.

## Aktuelle Kernunterlagen

| Unterlage | Pfad |
|---|---|
| Projektbericht | `01_Projektdokumentation/03_Controlling/Projektbericht_2026-12-15.md` |
| Funktions- und Sicherheitsanforderungen | `02_Anforderungsdokumentation/01_Lastenheft_Pflichtenheft/Funktions_und_Sicherheitsanforderungen.md` |
| Systemarchitektur | `03_Technische_Systemdokumentation/01_Architektur_Design/Systemarchitektur.md` |
| API-Referenz | `03_Technische_Systemdokumentation/03_API_Schnittstellen/API_Referenz.md` |
| Betrieb und Konfiguration | `03_Technische_Systemdokumentation/04_Deployment_Betrieb/Betrieb_und_Konfiguration.md` |
| Teststrategie | `03_Technische_Systemdokumentation/05_Testdokumentation/Teststrategie.md` |
| Bedienhandbuch | `04_Benutzerdokumentation/01_Handbuecher/Bedienhandbuch_AI_Tail_Air_Director.md` |
| Support und Fehlerbehebung | `04_Benutzerdokumentation/02_Support_Troubleshooting/Support_und_Fehlerbehebung.md` |
