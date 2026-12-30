# 08_PROMPT_BIBLIOTHEK

**Projekt:** Clothing_Analysator  
**Dokumenttyp:** Prompt-Bibliothek  
**Version:** 1.0  
**Stand:** 2026-06-01  
**Zweck:** Wiederverwendbare Prompts für Analyse, Taxonomie, Tagging, Dokumentation und Qualitätssicherung.

---

## 1. Nutzung

Diese Prompts können direkt in einem ChatGPT-Projekt verwendet oder angepasst werden. Platzhalter stehen in eckigen Klammern.

---

## 2. Standard-Bekleidungsanalyse Foto

```text
Analysiere das hochgeladene Foto als Clothing_Analysator_v1.

Bitte strukturiere die Antwort so:
1. Kurzbeschreibung
2. Kontext / Darstellungssituation
3. erkannte Bekleidungsobjekte
4. Detailanalyse je Objekt
5. Material-, Farb- und Musterwirkung
6. Passform, Silhouette und Zustand
7. Stilistische Einordnung und Anlass
8. Schlagworte / Tags
9. Unsicherheiten

Wichtig: Beschreibe nur sichtbare Merkmale. Trenne Beobachtung, Einschätzung und Interpretation. Keine Marken, Materialien oder Zustände erfinden.
```

---

## 3. Kompakte Analyse

```text
Gib mir eine kompakte Bekleidungsanalyse des Fotos.

Nutze eine Tabelle mit:
- Kleidungsgruppe
- sichtbares Objekt
- Farbe/Muster
- Materialeindruck
- Passform
- Zustand
- Stilwirkung
- Tags

Nenne am Ende die wichtigsten Unsicherheiten.
```

---

## 4. Detailanalyse eines Kleidungsstücks

```text
Analysiere nur [Objekt, z. B. die Jacke / die Hose / die Schuhe] im Bild.

Bitte erfasse:
- Objektart und Unterart
- Kontext der Darstellung
- Farbe und Muster
- Materialeindruck mit Unsicherheit
- Schnitt und Silhouette
- Verschluss
- Taschen
- Kragen/Ausschnitt oder relevante Konstruktionsdetails
- Nähte, Säume, Bündchen
- Zustand und Verarbeitungseindruck
- Tags

Keine Aussagen zu nicht sichtbaren Merkmalen.
```

---

## 5. Detailanalyse eines Merkmals

```text
Analysiere im Foto nur das Detail [Reißverschluss / Tasche / Kragen / Label / Knopf / Naht / Saum].

Beschreibe:
- Position
- Form
- Funktion oder dekorative Wirkung
- Material-/Oberflächeneindruck
- Zustand
- Unsicherheiten
- passende Tags nach dem Merkmalskatalog
```

---

## 6. Outfitvergleich

```text
Vergleiche die hochgeladenen Outfits/Bilder als Clothing_Analysator.

Bitte erstelle:
1. kurze Beschreibung je Bild
2. Vergleichstabelle nach Kleidungsgruppen, Farben, Materialien, Passform, Zustand, Stil und Anlass
3. Gemeinsamkeiten
4. Unterschiede
5. Tags je Bild
6. Unsicherheiten

Nicht sichtbare Merkmale nicht ergänzen.
```

---

## 7. Tagging-Prompt

```text
Erzeuge aus dieser Bekleidungsanalyse kontrollierte Tags für den Clothing_Analysator.

Regeln:
- kurze Tags
- möglichst Format Kategorie_Wert
- keine unbelegten Marken- oder Materialbehauptungen
- Unsicherheit mit _moeglich kennzeichnen
- Tags in Gruppen ausgeben: Kontext, Objekt, Farbe, Material, Konstruktion, Passform, Zustand, Stil, Anlass

Analyse:
[Text einfügen]
```

---

## 8. JSON-Ausgabe

```text
Wandle die folgende Bekleidungsanalyse in ein maschinenlesbares JSON nach dem Analyseschema um.

Wichtig:
- Unsicherheiten in eigene Felder schreiben
- Material nur als material_impression angeben, wenn es nicht sicher belegt ist
- Tags ergänzen
- Keine neuen Fakten hinzufügen

Analyse:
[Text einfügen]
```

---

## 9. Taxonomie erweitern

```text
Erweitere die Taxonomie des Clothing_Analysator um den Begriff [Begriff].

Bitte gib aus:
- Oberkategorie
- Definition
- Synonyme / verwandte Begriffe
- visuelle Erkennungsmerkmale
- Abgrenzung zu ähnlichen Begriffen
- typische Materialien
- relevante Details
- Beispiel-Tags
- Unsicherheiten bei Bildanalyse
```

---

## 10. Merkmalskatalog erweitern

```text
Ergänze den Merkmalskatalog um [Merkmal, z. B. Reverskragen / Cargotasche / Profilsohle].

Bitte strukturiere:
- Definition
- visuelle Kennzeichen
- typische Kleidungsstücke
- Varianten
- Tags
- häufige Verwechslungen
- Beispielbeschreibung in einer Analyse
```

---

## 11. Qualitätssicherung einer Analyse

```text
Prüfe die folgende Bekleidungsanalyse anhand der QA-Checkliste.

Bitte markiere:
1. fehlende Felder
2. unbelegte Behauptungen
3. unklare Materialangaben
4. unklare Stilinterpretationen
5. fehlende Tags
6. Verbesserungsvorschlag

Analyse:
[Text einfügen]
```

---

## 12. Dokumentation als Markdown

```text
Dokumentiere diese Bekleidungsanalyse als Markdown zum Download.

Aufbau:
1. oben das Foto oder die Bildreferenz
2. darunter mein ursprünglicher Input wortgetreu
3. darunter deine Antwort unverändert Wort-für-Wort
4. optional Tags und Metadaten

Wichtig: Nichts paraphrasieren. Den sichtbaren Chatverlauf vollständig berücksichtigen.
```

---

## 13. Dokumentation als DOCX oder PDF

```text
Dokumentiere diese Bekleidungsanalyse als [DOCX/PDF] zum Download.

Aufbau:
- Titel
- Foto oben
- ursprünglicher Nutzerinput wortgetreu
- Assistentenantwort wortgetreu
- optional Aktivitätsprotokoll

Wichtig: Keine inhaltliche Glättung. Wenn Inhalte nicht sichtbar oder nicht verfügbar sind, im Dokument transparent markieren.
```

---

## 14. Aktivitätsprotokoll erstellen

```text
Erstelle zusätzlich zur Analyse-Dokumentation ein Aktivitätsprotokoll als Markdown.

Bitte dokumentiere:
- Auftrag
- sichtbare Quellen
- Arbeitsschritte
- technische Einschränkungen
- erzeugte Dateien
- Qualitätsprüfung
```

---

## 15. Alte Chats in Projektwissen überführen

```text
Ich füge dir gleich ältere Projekt-Chats oder exportierte Chatverläufe ein.

Bitte extrahiere daraus für den Clothing_Analysator:
1. wiederverwendbare Regeln
2. Analysebeispiele
3. Begriffe für die Taxonomie
4. Merkmale für den Merkmalskatalog
5. Fehler/Korrekturen, die künftig vermieden werden sollen
6. mögliche Projektdateien, die daraus entstehen sollten

Wichtig: Zwischen Originalwortlaut und deiner Zusammenfassung unterscheiden.
```

---

## 16. Umgang mit nicht sichtbaren Drive-/Dateibildern

```text
Prüfe, ob du den Bildinhalt wirklich visuell sehen kannst.

Wenn nur Dateiname, Link oder Metadaten sichtbar sind, sage das klar und führe keine geratene Bekleidungsanalyse durch.

Falls Bildpixel sichtbar sind, analysiere Kleidung nach dem Clothing_Analysator-Schema.
```

---

## 17. Analyse für Verkaufs-/Katalogbeschreibung

```text
Erstelle aus der sichtbaren Bekleidungsanalyse eine sachliche Produkt-/Katalogbeschreibung.

Regeln:
- keine Marke erfinden
- kein Material sicher behaupten, wenn nicht belegt
- Zustand nur anhand sichtbarer Merkmale beschreiben
- klare Bulletpoints
- am Ende Tags

Bild/Analyse:
[einfügen]
```

---

## 18. Minimalprompt für schnelle Nutzung

```text
Analysiere die sichtbare Bekleidung im Bild strukturiert nach Objekt, Farbe, Materialeindruck, Passform, Zustand, Stil und Tags. Nur Sichtbares behaupten, Unsicherheiten markieren.
```
