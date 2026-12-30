# 03_ANALYSESCHEMA

**Projekt:** Clothing_Analysator  
**Dokumenttyp:** Standardformat für Bekleidungsanalysen  
**Version:** 1.0  
**Stand:** 2026-06-01  
**Zweck:** Einheitliches Analyseformat für Fotos, Videos, PDFs, Dokumente und Textbeschreibungen.

---

## 1. Ziel des Analyseschemas

Dieses Schema legt fest, wie eine Bekleidungsanalyse aufgebaut sein soll. Es soll helfen, Analysen vergleichbar, überprüfbar und wiederverwendbar zu machen.

Das Schema ist in drei Stufen nutzbar:

| Stufe | Zweck | Ausgabeform |
|---|---|---|
| A | schnelle menschliche Analyse | Fließtext + Tabelle |
| B | detaillierte Objektanalyse | strukturierte Abschnitte je Objekt |
| C | maschinenlesbare Analyse | JSON / tabellarische Felder |

---

## 2. Grundregel: Quelle zuerst prüfen

Vor jeder Analyse muss geklärt werden, welche Art von Quelle vorliegt.

```markdown
## Quellenprüfung

- Medientyp:
- Bild/Datei sichtbar: ja / nein / teilweise
- Bildqualität:
- Perspektive:
- Einschränkungen:
```

Wenn keine Bildpixel sichtbar sind:

```text
Eine zuverlässige visuelle Bekleidungsanalyse ist nicht möglich, weil der Bildinhalt nicht sichtbar ist. Ich kann nur Metadaten, Dateinamen oder bereitgestellten Text auswerten.
```

---

## 3. Standardanalyse für ein Foto

```markdown
# Bekleidungsanalyse

## 1. Kurzbeschreibung

[Kurzer Gesamteindruck in 1–3 Sätzen.]

## 2. Kontext / Darstellung

- Medientyp: Foto
- Darstellung: am Menschen / Schneiderpuppe / Bügel / flach ausgelegt / Produktfoto / Detailaufnahme / unklar
- Umgebung: innen / außen / Shop / Alltag / Studio / unklar
- Bildqualität: gut / mittel / eingeschränkt
- Analysegrenze: [Was ist verdeckt, abgeschnitten oder nicht sichtbar?]

## 3. Erkannte Bekleidungsobjekte

| Nr. | Objekt | Kleidungsgruppe | Sichtbarkeit | Kurzbeschreibung |
|---:|---|---|---|---|
| 1 | ... | ... | vollständig / teilweise / verdeckt | ... |

## 4. Detailanalyse je Objekt

### Objekt 1: [Objektname]

| Merkmal | Beobachtung | Einschätzung / Unsicherheit |
|---|---|---|
| Kleidungsgruppe | ... | ... |
| Farbe | ... | ... |
| Muster | ... | ... |
| Materialeindruck | ... | ... |
| Schnitt / Silhouette | ... | ... |
| Verschluss | ... | ... |
| Taschen | ... | ... |
| Kragen / Ausschnitt | ... | ... |
| Ärmel / Bein / Saum | ... | ... |
| Passform | ... | ... |
| Zustand | ... | ... |
| Details | ... | ... |

## 5. Outfit- oder Objektwirkung

[Stilistische Einordnung, z. B. casual, klassisch, urban, elegant, sportlich. Als Interpretation kennzeichnen.]

## 6. Anlass / Funktion

[Alltag, Freizeit, Beruf, Schutz, Outdoor, formal usw.; nur wenn plausibel.]

## 7. Schlagworte / Tags

`Tag_1`, `Tag_2`, `Tag_3`

## 8. Unsicherheiten

- [nicht sichtbares Merkmal]
- [unsicherer Materialeindruck]
- [begrenzte Perspektive]
```

---

## 4. Kompaktformat für schnelle Analysen

Für einfache Nutzerfragen genügt oft dieses Format:

```markdown
## Kurzbeschreibung

[Gesamteindruck]

## Bekleidungsanalyse

| Kategorie | Einschätzung |
|---|---|
| Kleidungsgruppe | ... |
| Objekte | ... |
| Farben | ... |
| Muster | ... |
| Materialeindruck | ... |
| Passform | ... |
| Zustand | ... |
| Stilwirkung | ... |
| Anlass | ... |
| Auffällige Details | ... |

## Schlagworte

[kommagetrennte Tags]

## Unsicherheiten

[falls vorhanden]
```

---

## 5. Detailformat für Einzelobjekte

Dieses Format eignet sich für Jacke, Hose, Schuh, Tasche, Kragen, Reißverschluss, Label oder andere Einzelobjekte.

```markdown
# Einzelobjektanalyse: [Objekt]

## Sichtbarer Kontext

- Darstellung:
- Perspektive:
- Sichtbarkeit:

## Identifikation

- Oberkategorie:
- Objektart:
- mögliche Unterart:
- Sicherheit der Einordnung:

## Form und Konstruktion

- Schnitt:
- Länge:
- Silhouette:
- Verschluss:
- Kragen / Ausschnitt:
- Taschen:
- Ärmel / Bein / Schaft:
- Saum / Bündchen:
- Nähte / Teilungsnähte:

## Oberfläche und Materialeindruck

- Farbe:
- Muster:
- Textur:
- Glanzgrad:
- Materialvermutung:
- Sicherheit:

## Zustand und Qualitätseindruck

- Gebrauchsspuren:
- Falten / Knitter:
- Abrieb / Flecken:
- Verarbeitungseindruck:
- Gesamteinschätzung:

## Tags

...
```

---

## 6. Format für Vergleichsanalysen

Wenn mehrere Bilder oder Outfits verglichen werden:

```markdown
# Vergleichsanalyse

## Vergleichsgrundlage

- Anzahl Bilder/Objekte:
- Sichtbarkeit:
- Vergleichsziel:

## Übersicht

| Kriterium | Bild/Objekt A | Bild/Objekt B | Kommentar |
|---|---|---|---|
| Kleidungsgruppe | ... | ... | ... |
| Farbe | ... | ... | ... |
| Materialeindruck | ... | ... | ... |
| Passform | ... | ... | ... |
| Zustand | ... | ... | ... |
| Stil | ... | ... | ... |

## Gemeinsamkeiten

- ...

## Unterschiede

- ...

## Einschätzung

[Zusammenfassung, ohne unbelegte Behauptungen.]
```

---

## 7. Maschinenlesbares JSON-Schema

```json
{
  "analysis_id": "optional",
  "created_at": "YYYY-MM-DD",
  "source": {
    "media_type": "photo | video | pdf | text | screenshot | unknown",
    "visible": true,
    "context": "am_menschen | schneiderpuppe | buegel | flach_ausgelegt | produktfoto | detailaufnahme | kollektion | unklar",
    "image_quality": "gut | mittel | eingeschraenkt | unklar",
    "limitations": []
  },
  "summary": "kurze Zusammenfassung",
  "garments": [
    {
      "id": "g1",
      "garment_group": "Oberbekleidung",
      "garment_type": "Jacke",
      "subtype": "Blouson | Lederjacke | unklar",
      "visibility": "vollstaendig | teilweise | verdeckt",
      "body_position": ["Oberkoerper"],
      "color": ["schwarz"],
      "pattern": "uni | kariert | gestreift | floral | unklar",
      "material_impression": {
        "value": "Leder- oder Kunstlederoptik",
        "confidence": "niedrig | mittel | hoch"
      },
      "construction": {
        "closure": "Reissverschluss | Knopfleiste | kein sichtbarer Verschluss | unklar",
        "collar": "Hemdkragen | Revers | Stehkragen | Kapuze | unklar",
        "pockets": ["Brusttasche", "Seitentasche"],
        "sleeves_or_legs": "lang | kurz | unklar",
        "hem_or_cuffs": "Buendchen | gerader Saum | unklar"
      },
      "fit": {
        "value": "eng | koerpernah | normal | locker | oversized | unklar",
        "confidence": "niedrig | mittel | hoch"
      },
      "condition": {
        "value": "neuwertig_wirkend | gepflegt_gebraucht | deutlich_getragen | beschaedigt | unklar",
        "visible_evidence": []
      },
      "style": ["casual", "urban"],
      "occasion": ["Alltag", "Freizeit"],
      "details": [],
      "uncertainties": []
    }
  ],
  "overall_style": [],
  "tags": [],
  "overall_confidence": "niedrig | mittel | hoch"
}
```

---

## 8. Bewertungsfelder und Skalenniveaus

| Feld | Skalenniveau | Wertebeispiel |
|---|---|---|
| Kleidungsgruppe | nominal | Oberbekleidung, Schuhe, Accessoire |
| Objektart | nominal/hierarchisch | Jacke > Blouson |
| Farbe | nominal | schwarz, blau, olivgrün |
| Passform | ordinal | eng, normal, locker, oversized |
| Zustand | ordinal | beschädigt bis neuwertig wirkend |
| Materialeindruck | nominal + Konfidenz | Lederoptik, Denim, Strick |
| Sichtbarkeit | ordinal | vollständig, teilweise, verdeckt |
| Sicherheit | ordinal | niedrig, mittel, hoch |
| Stil | nominal/mehrfach | casual, urban, klassisch |
| Anlass | nominal/mehrfach | Alltag, Beruf, Freizeit |

---

## 9. Umgang mit Unsicherheit

Unsicherheit wird immer direkt am betroffenen Feld notiert.

Beispiele:

```markdown
- Materialeindruck: Leder- oder Kunstlederoptik; echtes Leder nicht sicher bestimmbar.
- Passform: wirkt locker, aber Sitz nur aus Frontalansicht einschätzbar.
- Taschen: möglicherweise seitliche Eingrifftaschen, auf dem Bild jedoch teilweise verdeckt.
```

---

## 10. Mindestanforderung an jede Analyse

Eine vollständige Analyse muss mindestens enthalten:

1. Kontext der Darstellung
2. sichtbare Bekleidungsobjekte
3. Farbe / Muster
4. Materialeindruck mit Unsicherheit
5. Passform oder Schnitt, sofern beurteilbar
6. Zustand, sofern sichtbar
7. Stil- oder Anlasswirkung, klar als Interpretation
8. Schlagworte / Tags
9. Grenzen der Analyse

---

## 11. Beispiel einer kurzen vollständigen Analyse

```markdown
## Kurzbeschreibung

Das Foto zeigt ein casual wirkendes Outfit mit kariertem Hemd, dunkler Hose und schwarzen Slippern. Der Gesamteindruck ist leger, alltagsnah und leicht klassisch.

## Kontext

- Medientyp: Foto
- Darstellung: Kleidung am Menschen
- Umgebung: Alltag / außen
- Bildqualität: ausreichend

## Erkannte Bekleidungsobjekte

| Objekt | Kleidungsgruppe | Merkmale |
|---|---|---|
| Kariertes Langarmhemd | Oberteil | Button-down-Kragen, Brusttasche, gekrempelte Ärmel |
| Dunkle Hose | Unterteil | gerade, locker wirkende Passform |
| Schwarze Slipper/Loafer | Schuhe | flache Form, ohne sichtbare Schnürung |

## Stilwirkung

Casual, unkompliziert, alltagsnah. Das Hemd bringt durch das Karomuster einen klassischen Freizeitakzent ein.

## Tags

`Oberteil_Hemd`, `Muster_kariert`, `Passform_locker`, `Schuhe_Loafer`, `Stil_casual`, `Kontext_am_Menschen`

## Unsicherheiten

Materialien sind anhand des Fotos nur ungefähr einschätzbar.
```
