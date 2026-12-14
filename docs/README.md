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