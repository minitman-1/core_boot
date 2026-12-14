# 📂 05_Referenzmaterial_Extern (fremdes Lesematerial)

Ebooks, Handbücher Dritter, Datenblätter, Papers und Normen, die zum Verständnis des Projekts dienen, aber nicht von uns stammen.

**Git-Verhalten:** Der Inhalt dieses Ordners ist `.gitignore`t (Ebooks sind groß und oft urheberrechtlich geschützt). Versioniert werden nur diese `README.md` und die `INDEX.md`. Wer einzelne Dateien im Repository haben will, ergänzt Ausnahmen in der `.gitignore`.

### Pflicht bei jedem abgelegten Dokument
Eintrag in `INDEX.md`: Titel, Quelle (URL/Bezug), Lizenz bzw. Nutzungsrechte, Bezugsdatum, Relevanz für das Projekt. Ohne Eintrag ist ein frischer Checkout nicht nachvollziehbar.

### 📁 Unterverzeichnisse
* **`buecher/`**: Ebooks, Fachbücher, Handbücher Dritter.
* **`datenblaetter/`**: Datenblätter und API-Beschreibungen von Hardware/Sensoren/Kameras.
* **`papers_normen/`**: Wissenschaftliche Veröffentlichungen, Normen, Standards.

Die leeren Unterordner legt das Strukturskript an; Git verfolgt sie nicht.

### Hinweis für Agenten
Nie ganze Bücher oder PDFs einlesen. Zuerst `INDEX.md` lesen, dann gezielt nur die relevante Datei bzw. Seite. Siehe `AGENTS.md`, Abschnitt 4.