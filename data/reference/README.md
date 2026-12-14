# 📂 data/reference (bewusst git-versioniert)

Kleine Referenz- und Testdaten, die das Programm zum Laufen braucht oder gegen die getestet wird: Baselines, Fixtures,
Beispieldatensätze. Das Gegenteil von `data/runtime/` - hier landet nur, was absichtlich eingecheckt wird.

**Faustregel:** Passt es (in Summe) noch vernünftig ins Git-Repository (keine Video-Rohdaten, keine Modellgewichte - dafür siehe
`models/`), gehört es hierher, sobald es zum Nachvollziehen des Programmverhaltens gebraucht wird.