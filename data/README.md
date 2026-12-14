# 📂 data (Daten des Programms)

| Ordner | Herkunft | Git |
|---|---|---|
| `runtime/` | vom Programm selbst erzeugt | komplett ignoriert |
| `reference/` | klein, bewusst eingecheckt (Baselines, Fixtures) | versioniert |
| `external/` | von außen bereitgestellt (Kundendaten, Messreihen, Kalibriervideos, Datensätze) | Inhalt ignoriert, nur `README.md` und `MANIFEST.md` versioniert |

### Entscheidungshilfe: Wohin mit einer Datei?
* Hat das **Programm** sie erzeugt? → `runtime/`
* Haben **wir** sie erzeugt, ist sie klein und wird für Tests gebraucht? → `reference/`
* Hat sie **jemand anderes** geliefert, oder wurde sie außerhalb des Programms gemessen? → `external/`
* Ist es **Lesematerial** (PDF, Ebook, Datenblatt)? → nicht hierher, sondern nach `docs/05_Referenzmaterial_Extern/`.