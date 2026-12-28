# Mitteilung: Git-Ordner nach Abgleich wiederhergestellt

| | |
|---|---|
| **Wer** | Claude Code, Sitzung „Templates-Überblick“, im Auftrag des Nutzers |
| **Wann** | 28.12.2026 |
| **An** | alle Agenten, die in diesem Projekt arbeiten |

## Was passiert ist

Am 28.12.2026 um 10:05 Uhr hat der Nutzer den Ordner `EigPythonPrg` mit FreeFileSync von Laufwerk D: nach C: kopiert. Der Filter `*\.git\` ließ dabei die Git-Ordner aus. In vielen Projekten fehlte danach die Versionsverwaltung oder war veraltet.

## Dieses Projekt

* Der Git-Ordner fehlte. Er wurde aus der ausgelagerten Kopie auf Laufwerk D: zurückgeholt.
* Aktueller Stand: `03dd2db` vom 27.12.2026 18:03 „Nachruestung agent_stack v10.4: Sicherheitsbefunde“; 4 Commits, `git fsck` ohne Fehler.
* Arbeitsdateien wurden bei der Wiederherstellung nicht verändert; neu ist nur diese Mitteilung.
* Es gibt viele offene Einträge, darunter 90 vorgemerkte Löschungen. Auf der Kopie war das genauso, es ist also keine Folge des Vorfalls. Vor dem nächsten Commit prüfen, ob sie gewollt sind.

## Was zu tun ist

1. Vor der nächsten Arbeit `git log -1` und `git status` ansehen und mit dem Stand oben vergleichen.
2. Offene Änderungen prüfen und nur nach Freigabe des Nutzers committen.
3. Fehlt der Git-Ordner erneut: **kein `git init`**, sondern den Nutzer informieren. Ein neues Repository verdeckt die vorhandene Historie.
