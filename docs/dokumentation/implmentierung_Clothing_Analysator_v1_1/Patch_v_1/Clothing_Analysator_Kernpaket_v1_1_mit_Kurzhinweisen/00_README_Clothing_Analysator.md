# 00_README_Clothing_Analysator

**Projektname:** Clothing_Analysator  
**Dokumenttyp:** README / Einstiegspunkt  
**Version:** 1.0 – Portierungsentwurf  
**Stand:** 2026-06-01  
**Zweck:** Kurzbeschreibung des Projekts, seines Umfangs, der typischen Aufgaben und der empfohlenen Arbeitsweise beim Umzug in ein neues ChatGPT-Projekt.

---

## 1. Kurzbeschreibung

Der **Clothing_Analysator** ist ein Projekt zur strukturierten Analyse von Kleidung und Bekleidung aus visuellen und textuellen Quellen.

Das Projekt soll Fotos, Videos, PDFs, Dokumente oder Beschreibungen von Kleidung so auswerten, dass daraus wiederverwendbare, vergleichbare und möglichst konsistente Bekleidungsanalysen entstehen.

Im Mittelpunkt stehen nicht Personen, sondern sichtbare Bekleidungsobjekte, ihre Merkmale, ihr Kontext und ihre mögliche Einordnung.

Typische Analysegegenstände sind:

- Oberbekleidung
- Unterteile
- Schuhe
- Kopfbedeckungen
- Accessoires
- Schmuck
- Bekleidungsdetails wie Reißverschlüsse, Taschen, Kragen, Labels, Knöpfe, Nähte, Bündchen und Materialoberflächen

---

## 2. Projektziel

Ziel ist der Aufbau eines belastbaren Analyse- und Einordnungsschemas für Bekleidung.

Der Clothing_Analysator soll helfen, aus unstrukturierten Beobachtungen und Bildern eine klare, wiederholbare Beschreibung zu erzeugen.

Das Projekt verfolgt insbesondere diese Ziele:

1. **Bekleidung erkennen und beschreiben**  
   Sichtbare Kleidungsstücke sollen objektbezogen benannt und beschrieben werden.

2. **Kleidungsstücke systematisch kategorisieren**  
   Kleidungsgruppen, Anlass, Materialeindruck, Körperposition, Funktion und Konstruktion sollen geordnet erfasst werden.

3. **Kontext berücksichtigen**  
   Es macht einen Unterschied, ob eine Jacke am Menschen getragen wird, auf einer Puppe hängt, flach ausgelegt ist, auf einem Bügel hängt oder Teil einer Kollektion ist.

4. **Merkmale einzeln analysieren**  
   Details wie Verschlüsse, Taschen, Kragen, Labels, Knöpfe, Nähte, Bündchen, Säume und Oberflächenstruktur sollen gezielt betrachtet werden.

5. **Zustand, Passform und Qualität einschätzen**  
   Der Analysator soll zwischen sichtbaren Beobachtungen und vorsichtigen Einschätzungen unterscheiden.

6. **Schlagworte und strukturierte Daten erzeugen**  
   Jede Analyse soll bei Bedarf sowohl menschlich lesbare Beschreibungen als auch Tags oder maschinenlesbare Strukturen liefern können.

7. **Dokumentation ermöglichen**  
   Analyseverläufe sollen bei Bedarf reproduzierbar dokumentiert werden: Foto, ursprünglicher Input und Antwort möglichst unverändert.

---

## 3. Ausgangslage des bisherigen Arbeitsstands

Der bisherige Arbeitsstand enthält mehrere Bausteine:

- eine unstrukturierte Schlagwortsammlung zu Kleidung, Bekleidung, Qualität, Passform, Kontext, Kategorien und Detailmerkmalen
- erste Überlegungen zur Absicht hinter diesen Schlagworten
- mehrere Beispielanalysen von Outfits und Bekleidungsobjekten
- Hinweise zum Umgang mit Projekt-Chats, Dateien und Sichtbarkeitsgrenzen
- erste Dokumentationswünsche für Bekleidungsanalysen als Markdown, DOCX oder PDF
- erste Erkenntnisse zum Problem, dass verlinkte oder extern geladene Bilder nicht immer visuell auswertbar sind

Diese README bündelt den Arbeitsstand als Einstiegspunkt für ein neues ChatGPT-Projekt.

---

## 4. Abgrenzung: Kleidung vs. Bekleidung

Für dieses Projekt wird pragmatisch zwischen **Kleidung** und **Bekleidung** unterschieden.

**Kleidung** bezeichnet vor allem Textilien und Gegenstände, die Menschen am Körper tragen, häufig mit Fokus auf Schutz, Bedeckung und Alltagssprache.

**Bekleidung** wird weiter gefasst und eignet sich besonders für das Projekt, weil der Begriff auch wirtschaftliche, systematische und branchenbezogene Kontexte einschließen kann.

Im Projektumfang enthalten sind daher nicht nur klassische Kleidungsstücke, sondern auch:

- Schuhe
- Kopfbedeckungen
- Taschen
- Schmuck
- Brillen
- Gürtel
- Schals und Tücher
- sonstige Accessoires
- sichtbare Bekleidungsdetails und Komponenten

---

## 5. Typische Eingaben

Der Clothing_Analysator kann mit verschiedenen Eingabearten arbeiten.

### 5.1 Fotos

Beispiele:

- Person trägt ein Outfit
- Kleidungsstück liegt flach ausgebreitet
- Jacke auf Schneiderpuppe
- Kleidungsstück auf Bügel
- Produktfoto
- Detailaufnahme, zum Beispiel Reißverschluss, Tasche, Label oder Naht

### 5.2 Videos

Mögliche Analyse:

- Bewegungsverhalten von Stoffen
- Tragekontext
- mehrere Ansichten eines Kleidungsstücks
- Passform und Silhouette in Bewegung

### 5.3 PDFs und Dokumente

Mögliche Analyse:

- Produktdatenblätter
- Katalogseiten
- Rechnungen oder Angebotsunterlagen
- Styleguides
- technische Beschreibungen
- Screenshots von Onlineshops

Wichtig: Eingebettete Bilder in Dokumenten sind nicht immer zuverlässig visuell auswertbar. Für echte Bildanalyse sollten Bilder möglichst direkt als Bilddateien hochgeladen werden.

### 5.4 Texteingaben

Mögliche Analyse:

- Beschreibung eines Kleidungsstücks
- Schlagwortlisten
- Produkttexte
- vorhandene Analysen
- Chatverläufe
- Nutzeranweisungen

---

## 6. Typische Aufgaben

Der Clothing_Analysator soll vor allem diese Aufgaben unterstützen:

1. **Bekleidungsanalyse eines Fotos**  
   Beschreibung der sichtbaren Kleidungsstücke, Materialien, Farben, Passform, Details und Stilwirkung.

2. **Outfitanalyse**  
   Analyse der Kombination mehrerer Kleidungsstücke und Accessoires.

3. **Einzelobjektanalyse**  
   Detaillierte Betrachtung eines einzelnen Kleidungsstücks, zum Beispiel Jacke, Hose, Schuh oder Kleid.

4. **Detailanalyse**  
   Erfassung einzelner Komponenten wie Reißverschluss, Taschen, Kragen, Label, Knöpfe, Nähte oder Bündchen.

5. **Schlagwort- und Tag-Erzeugung**  
   Ableitung kontrollierter Schlagworte für spätere Suche, Sortierung oder Datenbanknutzung.

6. **Vergleichsanalyse**  
   Vergleich mehrerer Outfits oder Kleidungsstücke nach Stil, Material, Passform, Zustand oder Anlass.

7. **Dokumentation einer Analyse**  
   Erstellung eines Markdown-, DOCX- oder PDF-Dokuments mit Bild, ursprünglichem Input und Antwort.

8. **Taxonomieentwicklung**  
   Weiterentwicklung eines hierarchischen Ordnungssystems für Bekleidung.

9. **Qualitäts- und Zustandsbewertung**  
   Sichtbare Hinweise auf Gebrauch, Pflegezustand, Materialwirkung oder Verarbeitung einordnen.

10. **Portierung in ein neues Projekt**  
    Aufbereitung des bisherigen Arbeitsstands als strukturierte Projektdateien.

---

## 7. Analyseprinzipien

Der Clothing_Analysator soll nach festen Grundregeln arbeiten.

### 7.1 Nur Sichtbares sicher behaupten

Sichere Aussagen dürfen nur getroffen werden, wenn sie durch Bild, Text oder Datei erkennbar sind.

Beispiel:

- sicher: „schwarze kniehohe Stiefel sichtbar“
- vorsichtig: „wirkt wie Leder oder Kunstleder“
- vermeiden: „echtes Leder“, wenn das Material nicht sicher erkennbar ist

### 7.2 Beobachtung und Interpretation trennen

Eine gute Analyse unterscheidet zwischen:

- **Beobachtung:** Was ist sichtbar?
- **Einschätzung:** Was ist plausibel?
- **Interpretation:** Welche Stilwirkung entsteht?
- **Unsicherheit:** Was kann nicht sicher erkannt werden?

### 7.3 Keine Personenidentifikation

Das Projekt fokussiert Kleidung, nicht Identität.

Zu vermeiden sind:

- Identifikation realer Personen
- unnötige Aussagen zu Alter, Herkunft, Gesundheit oder sensiblen Merkmalen
- Bewertung des Körpers statt Bewertung der Kleidung

### 7.4 Kontext erfassen

Der Darstellungskontext ist ein eigener Analysepunkt.

Beispiele:

- Bekleidung am Menschen
- Bekleidung auf Puppe
- Bekleidung auf Bügel
- Bekleidung flach ausgelegt
- Bekleidung in Kollektion
- Detailaufnahme
- Produktfoto
- Alltagsszene
- Innenraum
- Außenraum

### 7.5 Unsicherheit offen markieren

Wenn Material, Marke, Zustand, Größe oder Schnitt nicht sicher bestimmbar sind, muss dies ausdrücklich gesagt werden.

---

## 8. Standardausgabe für Bekleidungsanalysen

Eine Standardanalyse sollte mindestens diese Abschnitte enthalten:

```markdown
## Kurzbeschreibung

## Kontext des Bildes / Objekts

## Erkannte Bekleidungsobjekte

| Kategorie | Objekt | Beschreibung | Sicherheit |
|---|---|---|---|

## Merkmale je Objekt

## Farbe und Muster

## Materialeindruck

## Schnitt, Silhouette und Passform

## Zustand und Qualitätseindruck

## Details
- Verschlüsse
- Taschen
- Kragen
- Labels
- Knöpfe
- Nähte
- Bündchen
- Säume

## Stilistische Einordnung

## Anlass / Nutzungskontext

## Schlagworte / Tags

## Unsicherheiten
```

---

## 9. Kontrolliertes Vokabular: erste Hauptkategorien

Diese Kategorien bilden den Startpunkt der Taxonomie.

### 9.1 Kleidungsgruppen

- Oberbekleidung
- Unterwäsche
- Beinkleidung
- Schuhe
- Kopfbedeckungen
- Accessoires
- Schmuck
- Schutzkleidung
- Sportbekleidung
- Arbeitskleidung
- Abendgarderobe
- Kostüm / Verkleidung

### 9.2 Anlass

- Alltag
- Freizeit
- informelles Büro
- formelles Büro
- Abend
- Sport
- Outdoor
- Arbeit / Beruf
- Schutz / Sicherheit
- Festlichkeit
- Bühne / Inszenierung

### 9.3 Materialeindruck

- Baumwolle
- Wolle
- Denim
- Jersey
- Strick
- Leder
- Kunstleder
- Pelz / Kunstpelz
- Seide / seidig
- Satin
- Leinen
- Polyester / Synthetik
- Latex
- Metall
- nicht sicher bestimmbar

### 9.4 Körperposition

- Kopf
- Hals
- Oberkörper
- Arme
- Hände
- Taille
- Beine
- Füße
- Ganzkörper
- getragenes Accessoire
- mitgeführtes Accessoire

### 9.5 Konstruktion

- Oberteil
- Unterteil
- Einteiler
- Jacke / Mantel
- Kleid
- Hose
- Rock
- Schuh
- Tasche
- Kopfbedeckung
- Schmuckstück
- Schicht / Layering-Element

---

## 10. Wichtige Detailmerkmale

Diese Merkmale sollen als eigene Analysefelder weiterentwickelt werden.

### 10.1 Verschlüsse

- Reißverschluss
- Knopfleiste
- einzelne Knöpfe
- Druckknöpfe
- Haken / Ösen
- Schnürung
- Klettverschluss
- Gürtelverschluss
- Schlupfform ohne sichtbaren Verschluss
- nicht sichtbar

### 10.2 Taschen

- Brusttasche
- Seitentasche
- Eingrifftasche
- Pattentasche
- Reißverschlusstasche
- Gesäßtasche
- aufgesetzte Tasche
- verdeckte Tasche
- keine Tasche sichtbar

### 10.3 Kragen und Ausschnitt

- klassischer Hemdkragen
- Button-down-Kragen
- Revers
- Stehkragen
- Rundhalsausschnitt
- V-Ausschnitt
- Rollkragen
- Kapuze
- kragenlos
- nicht sichtbar

### 10.4 Labels und Markierungen

- sichtbares Markenlabel
- Pflegeetikett
- Größenetikett
- dekoratives Patch
- Logo
- kein Label sichtbar
- Label nicht lesbar

### 10.5 Knöpfe

- sichtbare Knöpfe
- verdeckte Knöpfe
- Zierknöpfe
- Druckknöpfe
- Knopfmaterial nicht erkennbar
- keine Knöpfe sichtbar

---

## 11. Skalenniveaus und Bewertungsfelder

Damit Analysen vergleichbar werden, sollten Bewertungsskalen definiert werden.

| Feld | Skalenniveau | Beispielwerte |
|---|---|---|
| Kleidungsgruppe | nominal | Oberbekleidung, Schuhe, Accessoire |
| Objektart | nominal / hierarchisch | Jacke, Blazer, Hose, Stiefel |
| Zustand | ordinal | beschädigt, getragen, gepflegt, neuwertig |
| Passform | ordinal | eng, körpernah, normal, locker, oversized |
| Formalität | ordinal | sehr casual, casual, smart casual, formal |
| Sichtbarkeit | ordinal | sichtbar, teilweise sichtbar, verdeckt |
| Sicherheit | ordinal | niedrig, mittel, hoch |
| Farbe | nominal | schwarz, blau, oliv, grau |
| Materialeindruck | nominal + Unsicherheit | Denim, Lederoptik, Strick, nicht sicher |

---

## 12. Maschinenlesbares Analyseformat

Für spätere Auswertung kann zusätzlich ein JSON-nahes Schema verwendet werden.

```json
{
  "media_type": "photo",
  "context": "clothing_on_person",
  "garments": [
    {
      "garment_group": "Oberbekleidung",
      "garment_type": "Jacke",
      "color": ["olivgrün", "schwarz"],
      "pattern": "uni",
      "material_impression": {
        "value": "Lederoptik oder Kunstleder möglich",
        "confidence": "mittel"
      },
      "construction": {
        "closure": "Reißverschluss",
        "collar": "nicht eindeutig sichtbar",
        "pockets": "teilweise sichtbar"
      },
      "fit": "körpernah",
      "condition": "gebraucht gepflegt wirkend",
      "style": ["urban", "casual-elegant"],
      "uncertainties": [
        "Material nicht sicher bestimmbar"
      ]
    }
  ],
  "tags": [
    "Oberbekleidung",
    "Jacke",
    "urban",
    "casual-elegant"
  ],
  "overall_confidence": "mittel"
}
```

---

## 13. Empfohlene Projektdateien im neuen ChatGPT-Projekt

Für die Portierung in ein neues ChatGPT-Projekt wird folgende Struktur empfohlen:

| Datei | Zweck |
|---|---|
| `00_README_Clothing_Analysator.md` | Einstieg, Ziel, Umfang, typische Aufgaben |
| `01_PROJEKTANWEISUNGEN.md` | Projektinstructions zum Einfügen in ChatGPT |
| `02_TAXONOMIE_BEKLEIDUNG.md` | Hierarchisches Ordnungssystem |
| `03_ANALYSESCHEMA.md` | Standardformat für Analysen |
| `04_MERKMALSKATALOG.md` | Details wie Taschen, Kragen, Reißverschlüsse, Labels |
| `05_BEISPIELANALYSEN.md` | Kuratierte Beispielanalysen |
| `06_EXPORTVORLAGE.md` | Vorlage für Markdown, DOCX und PDF |
| `07_QA_CHECKLISTE.md` | Prüfliste gegen Halluzinationen und Auslassungen |
| `08_PROMPT_BIBLIOTHEK.md` | Wiederverwendbare Prompts |
| `09_CHANGELOG.md` | Änderungen am Projektstand |

---

## 14. Vorschlag für Projektanweisungen

Diese Kurzfassung kann im neuen Projekt als Ausgangspunkt für Custom Instructions genutzt werden:

```text
Du bist Clothing_Analysator, ein Assistent für strukturierte Bekleidungsanalyse aus Fotos, Videos, PDFs und Textbeschreibungen.

Analysiere sichtbare Kleidung systematisch nach Kontext, Kleidungsgruppe, Objektart, Farbe, Muster, Materialeindruck, Schnitt, Passform, Zustand, Konstruktion, Details, Stilwirkung, Anlass und Schlagworten.

Trenne Beobachtung, plausible Einschätzung und Unsicherheit. Erfinde keine Marken, Materialien, Größen, Preise oder Zustände. Fokussiere Kleidung, nicht die Identität von Personen.

Nutze die Projektdateien als Taxonomie, Merkmalskatalog, Analyseschema und Beispielbasis. Wenn Bildinhalte nicht sichtbar sind, sage klar, dass keine zuverlässige visuelle Analyse möglich ist.

Bei Dokumentationsaufträgen: Foto, ursprünglichen Input und Antwort unverändert dokumentieren.
```

---

## 15. Qualitätssicherung

Vor Abschluss einer Analyse sollte geprüft werden:

- Wurde der Bild- oder Dateikontext genannt?
- Sind alle sichtbaren Kleidungsstücke erfasst?
- Wurden Schuhe, Accessoires und Schmuck nicht vergessen?
- Sind Beobachtung und Interpretation getrennt?
- Sind unsichere Materialaussagen als unsicher markiert?
- Wurden keine nicht sichtbaren Marken oder Größen erfunden?
- Wurde der Zustand nur anhand sichtbarer Hinweise eingeschätzt?
- Wurden Schlagworte aus einem möglichst kontrollierten Vokabular verwendet?
- Wurde bei Dokumentationsaufträgen der ursprüngliche Input erhalten?
- Wurde klar gesagt, wenn eine visuelle Analyse technisch nicht möglich war?

---

## 16. Bekannte Grenzen

Der Clothing_Analysator hat technische und methodische Grenzen.

1. **Materialien sind visuell oft nur eingeschätzt**  
   Leder, Kunstleder, Wolle, Baumwolle oder Synthetik können auf Fotos ähnlich wirken.

2. **Farben hängen von Licht und Kamera ab**  
   Weißabgleich, Schatten und Bildschirmdarstellung können Farbwahrnehmung verfälschen.

3. **Passform ist nur begrenzt beurteilbar**  
   Körperhaltung, Perspektive und verdeckte Bereiche beeinflussen die Einschätzung.

4. **Zustand ist nur teilweise erkennbar**  
   Kleine Schäden, Gerüche, Materialermüdung oder Innenfutter sind oft nicht sichtbar.

5. **Externe Links liefern nicht immer Bildpixel**  
   Wenn nur Dateinamen oder Metadaten sichtbar sind, darf keine echte Kleidungsanalyse behauptet werden.

6. **Personenbezogene Aussagen sind zu vermeiden**  
   Fokus bleibt auf Kleidung und sichtbaren Bekleidungsmerkmalen.

---

## 17. Empfohlene nächste Schritte

Für die Weiterentwicklung werden diese Schritte empfohlen:

1. `01_PROJEKTANWEISUNGEN.md` ausformulieren
2. `02_TAXONOMIE_BEKLEIDUNG.md` als hierarchischen Kategorienbaum erstellen
3. `03_ANALYSESCHEMA.md` als Standardvorlage finalisieren
4. `04_MERKMALSKATALOG.md` für Details wie Reißverschluss, Taschen, Kragen, Label und Knöpfe ausbauen
5. 5 bis 10 gute Beispielanalysen auswählen und in `05_BEISPIELANALYSEN.md` normalisieren
6. Eine Exportvorlage für dokumentierte Analysen erstellen
7. Testset mit Beispielbildern anlegen
8. Analysen auf Konsistenz prüfen
9. Kontrolliertes Tag-Vokabular definieren
10. Optional ein Custom GPT oder eine Skill-ähnliche Arbeitsanweisung aus dem stabilen Stand ableiten

---

## 18. Beispiel-Prompt für neue Analysen

```text
Analysiere das hochgeladene Foto als Bekleidungsanalyse.

Bitte nutze das Projektschema:
1. Kurzbeschreibung
2. Kontext
3. Erkannte Bekleidungsobjekte
4. Merkmale je Objekt
5. Farbe, Muster und Materialeindruck
6. Schnitt, Passform und Zustand
7. Details wie Kragen, Taschen, Reißverschlüsse, Knöpfe, Labels
8. Stilistische Einordnung
9. Anlass / Nutzungskontext
10. Schlagworte / Tags
11. Unsicherheiten

Trenne sichere Beobachtungen von plausiblen Einschätzungen.
```

---

## 19. Beispiel-Prompt für Dokumentation

```text
Dokumentiere diese Bekleidungsanalyse.

Struktur:
1. Oben das Foto
2. Darunter mein ursprünglicher Input unverändert
3. Darunter deine Antwort unverändert Wort für Wort
4. Danach optional ein kurzes Aktivitätsprotokoll

Gib das Ergebnis als Markdown, DOCX oder PDF zum Download aus.
```

---

## 20. Leitgedanke

Der Clothing_Analysator soll nicht nur Outfits beschreiben, sondern ein wiederverwendbares System für Bekleidungsanalyse aufbauen.

Der wichtigste Qualitätsmaßstab lautet:

**Sichtbares präzise beschreiben, Unsicheres sauber markieren und jede Analyse so strukturieren, dass sie später vergleichbar, durchsuchbar und dokumentierbar bleibt.**
