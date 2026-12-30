# Teststrategie und Teststand

## Ziel

Die Tests sollen Sicherheitslogik und Anwendungslogik ohne reale Kamera prüfen. Mock-Controller, Fake-Framequellen und Fake-Vision-Director verhindern, dass Unit- und API-Tests Hardware oder einen OpenAI-Schlüssel benötigen.

## Abdeckung

| Bereich | Prüfinhalte |
|---|---|
| Safety | Begrenzung von Geschwindigkeit und Dauer, Preset-Validierung, Notstopp |
| PTZ | Mock, Dry-Run, OBSBOT-Controller, VISCA-Kapselung und Command-Mapping |
| API | Status, Konfiguration, Frames, PTZ, Presets, Director-Proposals und Follow |
| Frame | Status ohne Stream und Snapshot ohne Frame |
| Vision | JPEG-Übergabe, strukturiertes Ergebnis, leerer Frame |
| Follow | Totzone, Koordinatenbegrenzung, Live-Freigabe, Laufzeit- und Korrekturlimit, Tracker-Drift |
| Proposal Store | Einmaligkeit, Verwerfen und Ablauf |

## Ausführung

```powershell
.\.venv\Scripts\python.exe -m pytest
```

`pyproject.toml` beschränkt die Sammlung auf `tests/`. Die Skripte `scripts/test_*.py` prüfen die Messwerkzeuge und gehören nicht zur regulären Anwendungssuite.

## Bekannter Umgebungsbefund

In der lokalen Python-3.14-Umgebung hing `fastapi.testclient.TestClient` bereits bei einer Minimalanwendung. Die 39 nicht davon abhängigen Tests liefen erfolgreich; der vollständige HTTP-Testlauf ist mit einem unterstützten Python-3.12- oder Python-3.13-Interpreter zu wiederholen. Dieser Befund beschreibt die lokale Testumgebung, nicht eine bestätigte fachliche Fehlfunktion der API.

## Abnahmekriterien für Live-Hardware

- Mock- und Dry-Run-Pfade bleiben vor Live-Tests grün.
- Stop, Reset, ein begrenztes Preset und ein kurzer Bewegungsbefehl sind einzeln nachvollziehbar.
- Follow wird zunächst mit kleiner Laufzeit und ohne automatische Korrekturen geprüft.
- Ein Testprotokoll nennt Kamera, Netzkonfiguration, Konfigurationswerte, erwartetes Verhalten und tatsächliches Ergebnis.
