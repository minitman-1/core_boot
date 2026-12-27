# Sicherheitsbefunde

Befunde und Tipps mit Sicherheitsbezug: Zugangsdaten, Netzwerk, Abhängigkeiten, Datenschutz und Betriebssicherheit (z. B. ungewollte Bewegung von Geräten). Wann ein Eintrag Pflicht ist, regelt `AGENTS.md` Abschnitt 6.

**Nie geheime Werte eintragen** (Schlüssel, Passwörter, Tokens), nur die Fundstelle. Vor einer Veröffentlichung des Repos die offenen Befunde prüfen: Sie zeigen Angreifern, wo das Projekt verwundbar ist.

## Stufen

| Stufe | Bedeutung | Beispiel | Was folgt |
|---|---|---|---|
| 5 kritisch | Schaden ist möglich oder schon eingetreten, sofort ausnutzbar | Schlüssel in Git, offener Zugriff von außen | Arbeit anhalten, Nutzer sofort informieren |
| 4 hoch | Ausnutzbar, oder Gefahr für Personen und Geräte | Dienst ohne Anmeldung im Netz, Gerät bewegt sich ohne Freigabe | Nutzer im Chat informieren, vor dem nächsten Commit klären |
| 3 mittel | Schwachstelle unter bestimmten Bedingungen | ungeprüfte Eingabe aus dem lokalen Netz | einplanen |
| 2 niedrig | Härtung, geringes Risiko | veraltetes Paket ohne bekannte Lücke | bei Gelegenheit |
| 1 Tipp | Empfehlung ohne konkretes Risiko | bessere Voreinstellung | keine Frist |

Im Zweifel die höhere Stufe wählen und den Zweifel beim Risiko vermerken.

## Befunde

Neue Befunde unten anhängen, IDs fortlaufend (`S-001`, `S-002`, ...). Erledigte Befunde nicht löschen, sondern den Status ändern. Status: `offen`, `in Arbeit`, `erledigt (Datum)`, `akzeptiert (Datum)`. `akzeptiert` setzt nur der Nutzer.

| ID | Datum | Stufe | Fundstelle | Risiko | Maßnahme | Status | Gemeldet von |
|---|---|---|---|---|---|---|---|