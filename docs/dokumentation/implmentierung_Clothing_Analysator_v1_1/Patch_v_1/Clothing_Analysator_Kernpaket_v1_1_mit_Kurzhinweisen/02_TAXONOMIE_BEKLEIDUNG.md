# 02_TAXONOMIE_BEKLEIDUNG

**Projekt:** Clothing_Analysator  
**Dokumenttyp:** Taxonomie / Ordnungssystem  
**Version:** 1.0  
**Stand:** 2026-06-01  
**Zweck:** Einheitliche Begriffe und Kategorien für die Analyse von Kleidung, Bekleidung, Schuhen und Accessoires.

---

## 1. Zweck der Taxonomie

Diese Taxonomie dient als kontrolliertes Ordnungssystem für den Clothing_Analysator. Sie soll dafür sorgen, dass ähnliche Kleidungsstücke, Merkmale und Kontexte wiederholbar gleich benannt werden.

Die Taxonomie ist bewusst pragmatisch aufgebaut. Sie soll in ChatGPT-Projekten, Markdown-Dokumentationen, JSON-Ausgaben und später auch in Tabellen oder Datenbanken nutzbar sein.

---

## 2. Grundbegriffe

### 2.1 Kleidung

**Kleidung** bezeichnet Textilien und Gegenstände, die Menschen am Körper tragen. Der Begriff ist alltagssprachlich und funktional geprägt: Bedeckung, Schutz, Wärme, Ausdruck und Tragepraxis.

### 2.2 Bekleidung

**Bekleidung** wird im Projekt weiter gefasst. Der Begriff eignet sich für eine systematische, wirtschaftliche und analytische Betrachtung. Er kann neben Kleidungsstücken auch Schuhe, Kopfbedeckungen, Schmuck, Taschen, Brillen und andere Accessoires umfassen.

### 2.3 Bekleidungsobjekt

Ein **Bekleidungsobjekt** ist ein einzelnes analysierbares Objekt, zum Beispiel:

- Jacke
- Hose
- Hemd
- Kleid
- Schuh
- Schal
- Tasche
- Mütze
- Knopf
- Reißverschluss
- Label

### 2.4 Outfit

Ein **Outfit** ist die Kombination mehrerer Bekleidungsobjekte, die zusammen getragen oder präsentiert werden.

---

## 3. Oberste Analyseebenen

Jede Analyse kann auf mehreren Ebenen stattfinden:

| Ebene | Frage | Beispiel |
|---|---|---|
| Medientyp | Woher stammt die Information? | Foto, Video, PDF, Text |
| Kontext | Wie wird Kleidung dargestellt? | am Menschen, Puppe, Bügel |
| Objekt | Was ist sichtbar? | Jacke, Jeans, Stiefel |
| Merkmal | Welche Details hat das Objekt? | Kragen, Taschen, Reißverschluss |
| Bewertung | Wie wirkt es? | gepflegt, gebraucht, formal |
| Bedeutung | Welche Funktion/Stilwirkung hat es? | Schutz, Zugehörigkeit, Eleganz |

---

## 4. Medientypen

| Code | Beschreibung |
|---|---|
| `photo` | Foto / Einzelbild |
| `video` | Video / Bewegungssequenz |
| `pdf` | PDF oder Katalogseite |
| `doc` | Dokument, z. B. DOCX |
| `text` | reine Textbeschreibung |
| `screenshot` | Screenshot einer Seite/App |
| `unknown` | Quelle unklar |

---

## 5. Darstellungskontext

Der Kontext ist besonders wichtig, weil dasselbe Kleidungsstück je nach Präsentation anders bewertet werden kann.

| Code | Beschreibung | Beispiel |
|---|---|---|
| `am_menschen` | Kleidung wird getragen | Outfitfoto |
| `schneiderpuppe` | Objekt auf Puppe/Mannequin | Jacke auf Torso |
| `buegel` | Objekt hängt auf Bügel | Hemd im Shop |
| `flach_ausgelegt` | Objekt liegt flach | Flatlay |
| `produktfoto` | isoliertes Produktbild | Onlineshopfoto |
| `detailaufnahme` | Ausschnitt/ROI | Reißverschluss, Label |
| `kollektion` | mehrere Objekte zusammen | Kleiderstange, Lookbook |
| `umfeld_alltag` | reale Situation | Café, Straße, Wohnung |
| `unklar` | Kontext nicht sicher bestimmbar | enger Ausschnitt |

---

## 6. Hauptgruppen der Bekleidung

### 6.1 Oberbekleidung

Kleidungsstücke, die außen am Oberkörper oder als äußere Schicht getragen werden.

Beispiele:

- Jacke
- Mantel
- Blazer / Sakko
- Weste
- Parka
- Blouson / Bomberjacke
- Lederjacke / Kunstlederjacke
- Regenjacke
- Strickjacke

### 6.2 Oberteile

Kleidungsstücke für den Oberkörper, meist unter oder ohne äußere Schicht getragen.

Beispiele:

- Hemd
- Bluse
- T-Shirt
- Top
- Pullover
- Sweatshirt
- Hoodie
- Tunika

### 6.3 Unterteile / Beinkleider

Kleidungsstücke für Hüfte, Beine oder Unterkörper.

Beispiele:

- Hose
- Jeans
- Stoffhose
- Shorts
- Rock
- Leggings
- Strumpfhose

### 6.4 Einteiler

Kleidungsstücke, die Ober- und Unterkörper zusammen abdecken.

Beispiele:

- Kleid
- Overall
- Jumpsuit
- Anzug als Set
- Kostüm als Set
- Arbeitsanzug

### 6.5 Unterwäsche / körpernahe Basisschicht

Nur analysieren, wenn sachlich relevant, sichtbar und nicht unangemessen intim.

Beispiele:

- Unterhemd
- BH / Bustier, falls klar und angemessen sichtbar
- Slip / Unterhose, nur bei sachlichem Produktkontext
- Thermounterwäsche

### 6.6 Schuhe

Beispiele:

- Sneaker
- Loafer / Slipper
- Stiefel
- Stiefeletten
- Sandalen
- Pumps
- Arbeitsschuhe
- Sportschuhe

### 6.7 Kopfbedeckungen

Beispiele:

- Mütze
- Kappe
- Hut
- Barett / Baskenmütze
- Helm
- Stirnband

### 6.8 Accessoires

Beispiele:

- Schal
- Tuch
- Gürtel
- Tasche
- Rucksack
- Handschuhe
- Brille / Sonnenbrille
- Portemonnaie

### 6.9 Schmuck

Beispiele:

- Ring
- Halskette
- Armband
- Uhr
- Ohrringe
- Brosche

---

## 7. Einordnung nach Anlass

| Code | Beschreibung | Beispiele |
|---|---|---|
| `alltag` | normale Alltagskleidung | Jeans, Hemd, Sneaker |
| `freizeit` | Freizeit / informell | lockere Outfits |
| `beruf` | beruflicher Kontext | Hemd, Blazer, Arbeitshose |
| `formal` | gehoben / offiziell | Anzug, Kostüm, Abendkleid |
| `sport` | Sportbekleidung | Trainingshose, Funktionsshirt |
| `outdoor` | Witterung / Natur | Parka, Regenjacke, Wanderschuh |
| `schutz` | Schutz-/Arbeitskleidung | Warnweste, Sicherheitsschuh |
| `festlich` | Feier / Event | Abendgarderobe |
| `kostuem` | Kostümierung / Darstellung | Theater, Karneval |
| `unklar` | Anlass nicht sicher erkennbar | neutraler Ausschnitt |

---

## 8. Einordnung nach Körperposition

| Position | Beispiele |
|---|---|
| Kopf | Mütze, Hut, Barett, Helm |
| Hals | Schal, Tuch, Krawatte, Halskette |
| Oberkörper | Hemd, Bluse, Jacke, Pullover |
| Arme/Hände | Handschuhe, Armbänder, Ärmel |
| Taille/Hüfte | Gürtel, Bund, Tasche |
| Beine | Hose, Rock, Kleid, Strumpfhose |
| Füße | Schuhe, Stiefel, Socken |
| Ganzkörper | Kleid, Overall, Mantel |

---

## 9. Einordnung nach Funktion

| Funktion | Beschreibung |
|---|---|
| Bedeckung | Körper bedecken |
| Wärme | Kälteschutz |
| Wetterschutz | Regen, Wind, Sonne |
| Schutz | physischer Schutz, Arbeitsschutz |
| Bewegungsfreiheit | Sport, Arbeit, Alltag |
| Repräsentation | formeller oder sozialer Ausdruck |
| Zugehörigkeit | Uniform, Subkultur, Gruppencode |
| Schmuck / Dekoration | ästhetische Wirkung |
| Transport | Taschen, Rucksäcke |
| Identifikation | sichtbares Label, Logo, Uniformmerkmal |

---

## 10. Materialfamilien

Materialien aus Bildern sind oft nur als Eindruck bestimmbar. Deshalb immer zwischen sicherer Angabe und optischem Eindruck unterscheiden.

| Materialfamilie | Typische Hinweise im Bild | Formulierung |
|---|---|---|
| Baumwolle / Baumwollmischung | matte textile Fläche, Hemd/T-Shirt | „wirkt baumwollartig“ |
| Denim | diagonale Köperstruktur, Jeansoptik | „Denim/Jeansstoff“ |
| Wolle / Strick | Faserigkeit, Strickstruktur | „strickartig / wollig wirkend“ |
| Leder | Glanz, Narbung, feste Oberfläche | „Leder- oder Kunstlederoptik“ |
| Kunstleder | gleichmäßiger Glanz, glatte Oberfläche | „Kunstleder möglich“ |
| Synthetik / Funktionsmaterial | glatte Oberfläche, Sport/Outdoor | „funktional/synthetisch wirkend“ |
| Seide / Satin | starker Glanz, fließender Fall | „satinartig glänzend“ |
| Leinen | unregelmäßige Textur, knittrig | „leinenartig“ |
| Pelz / Kunstpelz | haarige Oberfläche | „Fell-/Kunstfelloptik“ |
| Metall | harte glänzende Elemente | Reißverschluss, Knöpfe, Schmuck |

---

## 11. Konstruktion

### 11.1 Grundkonstruktion

| Kategorie | Beispiele |
|---|---|
| Oberteil | Hemd, Bluse, T-Shirt, Pullover |
| Unterteil | Hose, Rock, Shorts |
| Einteiler | Kleid, Overall |
| Außenlage | Jacke, Mantel, Blazer |
| Schuh | Sneaker, Stiefel, Loafer |
| Accessoire | Schal, Tasche, Gürtel |

### 11.2 Verschlüsse

- Reißverschluss
- Knopfleiste
- Druckknöpfe
- Haken/Ösen
- Schnürung
- Klettverschluss
- Gürtel / Bindeband
- offen getragen
- kein sichtbarer Verschluss

### 11.3 Kragen / Ausschnitt

- klassischer Hemdkragen
- Button-down-Kragen
- Reverskragen
- Stehkragen
- Rundhals
- V-Ausschnitt
- Rollkragen
- Kapuze
- kein Kragen sichtbar

### 11.4 Taschen

- Brusttasche
- Seitentasche
- Eingrifftasche
- Pattentasche
- Leistentasche
- Kängurutasche
- Gesäßtasche
- Cargotasche
- nicht sichtbar

---

## 12. Passform-Skala

| Wert | Bezeichnung | Beschreibung |
|---|---|---|
| 1 | sehr eng | stark körperbetont, wenig Spielraum |
| 2 | eng / körpernah | nah am Körper, aber tragbar |
| 3 | normal | durchschnittliche Weite |
| 4 | locker | sichtbar Bewegungsfreiheit |
| 5 | oversized | bewusst deutlich übergroß |
| 0 | unklar | nicht beurteilbar |

Zusätzlich können Silhouetten notiert werden:

- gerade
- tailliert
- A-Linie
- kastig
- weit
- schmal zulaufend
- cropped / kurz
- lang / überlang

---

## 13. Zustands-Skala

| Wert | Bezeichnung | Beschreibung |
|---|---|---|
| 5 | neuwertig wirkend | keine sichtbaren Gebrauchsspuren |
| 4 | gepflegt gebraucht | leichte Nutzung möglich, keine Schäden sichtbar |
| 3 | deutlich getragen | erkennbare Falten, Abrieb, Gebrauchsspuren |
| 2 | abgenutzt | stärkere Spuren, Verformung, Flecken möglich |
| 1 | beschädigt | Risse, Löcher, Defekte sichtbar |
| 0 | unklar | Zustand nicht beurteilbar |

Wichtig: Zustand nur anhand sichtbarer Hinweise einschätzen.

---

## 14. Qualitäts-/Verarbeitungsmerkmale

Qualität wird im Projekt nicht als absolutes Urteil verstanden, sondern als sichtbare Merkmalsgesamtheit in Bezug auf Zweck und Ausführung.

Mögliche sichtbare Hinweise:

- saubere Nähte
- gleichmäßiger Fall
- stabile Kanten
- symmetrische Verarbeitung
- hochwertig wirkende Knöpfe / Reißverschlüsse
- Materialdicke
- Futter sichtbar
- Verformungen
- Pilling
- Abrieb
- offene Nähte
- Flecken
- Knittergrad

Skala:

| Wert | Bezeichnung |
|---|---|
| hoch | sichtbar sorgfältige Verarbeitung / wertiger Eindruck |
| mittel | durchschnittlich / keine klaren Mängel |
| niedrig | sichtbare Mängel oder einfache Verarbeitung |
| unklar | nicht ausreichend sichtbar |

---

## 15. Stil- und Wirkungskategorien

Stil ist Interpretation. Deshalb sollte Stil immer als Wirkung formuliert werden.

| Stilcode | Beschreibung |
|---|---|
| `casual` | leger, alltagsnah |
| `smart_casual` | gepflegt, aber nicht formal |
| `klassisch` | zeitlos, reduziert, konventionell |
| `urban` | städtisch, modern, straßennah |
| `sportlich` | bewegungs- oder funktionsorientiert |
| `outdoor` | wetter-/naturbezogen |
| `elegant` | gehoben, fein, formaler Eindruck |
| `vintage` | vergangenheitsbezogene Anmutung |
| `avantgardistisch` | experimentell, modisch betont |
| `minimalistisch` | reduziert, wenig Details |
| `rockig` | Lederoptik, Schwarz, robuste Details |
| `boho` | weich, frei, ethnisch/folkloristisch inspiriert |
| `beruflich` | arbeits-/bürobezogen |
| `unklar` | Stil nicht sicher einordbar |

---

## 16. Kontrollierte Tag-Struktur

Empfohlenes Tag-Format:

```text
Kategorie_Wert
```

Beispiele:

- `Kontext_am_Menschen`
- `Gruppe_Oberbekleidung`
- `Objekt_Jacke`
- `Farbe_schwarz`
- `Material_Lederoptik_moeglich`
- `Verschluss_Reissverschluss`
- `Passform_locker`
- `Zustand_gepflegt_wirkend`
- `Stil_urban`
- `Anlass_Alltag`

Für einfache menschliche Tags können auch Kurzformen genutzt werden:

```text
Jacke, Jeans, Sneaker, Casual, urban, Lederoptik, Reissverschluss, lockere Passform
```

---

## 17. Erweiterungslogik

Neue Begriffe sollen nach diesem Muster ergänzt werden:

1. Begriff nennen
2. übergeordnete Kategorie bestimmen
3. Synonyme notieren
4. visuelle Erkennungsmerkmale beschreiben
5. Abgrenzung zu ähnlichen Begriffen festlegen
6. Beispiel-Tags definieren
7. Unsicherheiten dokumentieren

Beispiel:

```markdown
### Blouson
- Oberkategorie: Oberbekleidung > Jacke
- Synonyme/Nähe: Bomberjacke, kurze Jacke
- Merkmale: hüftkurz, Bündchen an Saum/Ärmeln, oft Reißverschluss
- Abgrenzung: Mantel ist länger; Blazer hat Revers und formellere Konstruktion
- Tags: Objekt_Blouson, Gruppe_Oberbekleidung, Saum_Buendchen
```
