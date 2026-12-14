# 📂 data/external (von außen bereitgestellte Eingangsdaten)

Daten, die **nicht** vom Programm erzeugt wurden: Kundendaten, Messreihen (z.B. Sensor-Exporte vom Handy), Kalibriervideos,
öffentliche Datensätze.

**Grundsatz:** Eingangsdaten sind read-only. Nie verändern; bereinigte oder abgeleitete Fassungen gehören nach
`data/runtime/` (jederzeit neu erzeugbar) oder, wenn klein und bewusst gewollt, nach `data/reference/`.

**Git-Verhalten:** Der Inhalt dieses Ordners ist `.gitignore`t (meist groß, teils vertraulich). Versioniert werden nur diese
`README.md` und die `MANIFEST.md`.

### Pflicht bei jeder abgelegten Datei oder Datei-Gruppe
Eintrag in `MANIFEST.md`: Quelle bzw. Lieferant, Datum, Lizenz/Vertraulichkeit, SHA256-Prüfsumme, Kurzbeschreibung.
Prüfsumme erzeugen: `Get-FileHash <datei> -Algorithm SHA256`.

Vertrauliche Daten (z.B. Personenbezug) gehören zusätzlich nach `.private/` bzw. nicht in dieses Projekt - im Zweifel vorher klären.