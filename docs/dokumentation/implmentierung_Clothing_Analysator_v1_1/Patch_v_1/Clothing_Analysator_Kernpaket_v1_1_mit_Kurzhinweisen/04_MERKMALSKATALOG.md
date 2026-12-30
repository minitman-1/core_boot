# 04_MERKMALSKATALOG

**Projekt:** Clothing_Analysator  
**Dokumenttyp:** Merkmalskatalog / Feature-Liste  
**Version:** 1.0  
**Stand:** 2026-06-01  
**Zweck:** Sammlung sichtbarer Merkmale für Bekleidungsobjekte, Details und Accessoires.

---

## 1. Zweck des Merkmalskatalogs

Der Merkmalskatalog beschreibt, worauf der Clothing_Analysator bei der visuellen Analyse achten soll. Er ergänzt die Taxonomie: Die Taxonomie sagt, **welche Kategorien** existieren; der Merkmalskatalog sagt, **welche konkreten Merkmale** beobachtet werden sollen.

---

## 2. Allgemeine Objektmerkmale

Für jedes Bekleidungsobjekt möglichst erfassen:

| Merkmal | Beschreibung | Beispiel |
|---|---|---|
| Objektart | Name des Kleidungsstücks | Jacke, Jeans, Stiefel |
| Kleidungsgruppe | Oberbekleidung, Schuhe usw. | Oberbekleidung |
| Sichtbarkeit | vollständig, teilweise, verdeckt | teilweise sichtbar |
| Farbe | Haupt- und Nebenfarben | schwarz, olivgrün |
| Muster | optische Wiederholung | kariert, gestreift |
| Materialeindruck | optische Materialwirkung | Denim, Lederoptik |
| Textur | Oberfläche | glatt, grob, gerippt |
| Schnitt | Grundform | gerade, tailliert, weit |
| Passform | Sitz am Körper | locker, körpernah |
| Zustand | Gebrauch / Schäden | gepflegt wirkend |
| Funktion | Schutz, Schmuck, Alltag | Wetterschutz |
| Stilwirkung | Interpretation | casual, urban |

---

## 3. Verschlüsse

### 3.1 Reißverschluss

Zu erfassende Merkmale:

- sichtbar / nicht sichtbar
- mittig / seitlich / asymmetrisch
- durchgehend / kurz
- verdeckt / offen sichtbar
- metallisch / farblich angepasst
- mit Zipperanhänger / ohne erkennbaren Anhänger
- geschlossen / geöffnet

Formulierungen:

- „mittiger Reißverschluss sichtbar“
- „seitlicher Reißverschluss am Stiefel sichtbar“
- „Verschluss nicht sicher erkennbar“

Tags:

- `Verschluss_Reissverschluss`
- `Reissverschluss_mittig`
- `Reissverschluss_seitlich`
- `Reissverschluss_sichtbar`

### 3.2 Knöpfe

Zu erfassende Merkmale:

- Anzahl sichtbar
- Knopfleiste / Einzelknopf
- Materialeindruck: Kunststoff, Metall, Perlmuttoptik, Hornoptik
- Farbe
- Größe
- verdeckt / sichtbar
- offen / geschlossen

Formulierungen:

- „sichtbare Knopfleiste“
- „große dunkle Knöpfe“
- „Knopfmaterial nicht sicher bestimmbar“

Tags:

- `Verschluss_Knoepfe`
- `Knoepfe_sichtbar`
- `Knopfleiste`

### 3.3 Druckknöpfe

Merkmale:

- metallische Druckknöpfe
- verdeckte Druckknöpfe
- Druckknopfleiste
- Kombination mit Reißverschluss

Tags:

- `Verschluss_Druckknoepfe`

### 3.4 Schnürung

Merkmale:

- Schuhschnürung
- Korsett-/Zierschnürung
- Kordelzug
- Bindeband
- sichtbare Ösen

Tags:

- `Verschluss_Schnuerung`
- `Detail_Kordelzug`

### 3.5 Klettverschluss, Haken, Ösen, Gürtel

Merkmale:

- funktional / dekorativ
- verdeckt / sichtbar
- Position
- Materialeindruck

Tags:

- `Verschluss_Klett`
- `Verschluss_HakenOesen`
- `Verschluss_Guertel`

---

## 4. Taschen

### 4.1 Grundfragen

- Sind Taschen sichtbar?
- Wie viele Taschen sind sichtbar?
- Wo befinden sie sich?
- Sind sie funktional oder dekorativ?
- Haben sie Klappen, Reißverschlüsse oder Knöpfe?

### 4.2 Taschentypen

| Typ | Beschreibung | Häufig bei |
|---|---|---|
| Brusttasche | Tasche auf Brusthöhe | Hemden, Jacken |
| Seitentasche | seitliche Tasche | Jacken, Hosen |
| Eingrifftasche | Öffnung zum Eingreifen | Hosen, Mäntel |
| Pattentasche | Tasche mit Klappe | Jacken, Mäntel |
| Leistentasche | schmale Öffnung | Blazer, Mäntel |
| Kängurutasche | große Fronttasche | Hoodies |
| Gesäßtasche | Rückseite Hose | Jeans |
| Cargotasche | große aufgesetzte Tasche am Bein | Cargohosen |
| Innentasche | innen, meist nicht sichtbar | Jacken |

Tags:

- `Tasche_Brusttasche`
- `Tasche_Seitentasche`
- `Tasche_Pattentasche`
- `Tasche_Cargotasche`
- `Taschen_nicht_sichtbar`

---

## 5. Kragen und Ausschnitte

### 5.1 Kragentypen

| Typ | Beschreibung |
|---|---|
| Hemdkragen | klassischer Klappkragen |
| Button-down-Kragen | Kragenspitzen mit Knöpfen fixiert |
| Reverskragen | typisch bei Blazer, Sakko, Mantel |
| Stehkragen | steht am Hals hoch |
| Schalkragen | weich gerundet, oft bei Strick/Mantel |
| Kapuze | angesetzte Kopfbedeckung |
| Rollkragen | hoher umgeschlagener Kragen |
| kein Kragen | z. B. T-Shirt, Rundhals |

### 5.2 Ausschnitte

- Rundhals
- V-Ausschnitt
- U-Boot-Ausschnitt
- quadratischer Ausschnitt
- tiefer Ausschnitt
- hochgeschlossen
- nicht sichtbar

Tags:

- `Kragen_Hemdkragen`
- `Kragen_ButtonDown`
- `Kragen_Revers`
- `Kragen_Stehkragen`
- `Ausschnitt_Rundhals`
- `Ausschnitt_V`

---

## 6. Ärmel, Hosenbeine und Längen

### 6.1 Ärmel

Merkmale:

- ärmellos
- Kurzarm
- Halbarm
- Langarm
- hochgekrempelt
- Raglanärmel
- überschnittene Schulter
- Manschette
- Bündchen

Tags:

- `Aermel_lang`
- `Aermel_kurz`
- `Aermel_gekrempelt`
- `Manschette_sichtbar`
- `Buendchen_Aermel`

### 6.2 Hosenbeine

Merkmale:

- lang
- cropped / verkürzt
- gerade
- schmal zulaufend
- weit
- ausgestellt
- hochgekrempelt

Tags:

- `Hosenbein_gerade`
- `Hosenbein_weit`
- `Hosenbein_cropped`
- `Hosenbein_gekrempelt`

### 6.3 Kleid-/Rocklängen

- mini
- knielang
- midi
- maxi
- unklar / verdeckt

---

## 7. Säume, Bündchen und Abschlüsse

Merkmale:

- gerader Saum
- gerippter Saum
- elastisches Bündchen
- offener Saum
- ausgefranster Saum
- umgeschlagener Saum
- Saum mit Kordelzug

Tags:

- `Saum_gerade`
- `Saum_gerippt`
- `Saum_ausgefranst`
- `Buendchen_gerippt`

---

## 8. Nähte und Verarbeitung

Zu beachten:

- sichtbare Teilungsnähte
- Abnäher
- Steppnähte
- Ziernähte
- Doppelnähte
- Overlockkante
- Futterkante
- Symmetrie
- offene oder beschädigte Naht

Formulierungen:

- „sichtbare Teilungsnähte geben der Jacke Struktur“
- „Nähte wirken sauber, soweit erkennbar“
- „Verarbeitung nur eingeschränkt beurteilbar“

Tags:

- `Naht_Teilungsnaht`
- `Naht_Steppnaht`
- `Verarbeitung_sauber_wirkend`
- `Naht_Beschaedigung_sichtbar`

---

## 9. Labels, Logos und Markenhinweise

Grundregel: Marken nur nennen, wenn sie wirklich sichtbar und lesbar sind.

Zu erfassen:

- Label sichtbar / nicht sichtbar
- Position: Nacken, Saum, Brust, Tasche, Schuhzunge, Sohle
- lesbar / nicht lesbar
- Logoform sichtbar, aber nicht identifizierbar
- Pflegeetikett / Markenetikett / Größenetikett

Formulierungen:

- „ein Label ist sichtbar, aber nicht lesbar“
- „kein eindeutiger Markenhinweis erkennbar“
- „Logo/Marke nicht sicher bestimmbar“

Tags:

- `Label_sichtbar`
- `Label_nicht_lesbar`
- `Marke_nicht_bestimmbar`

---

## 10. Farben

### 10.1 Farbarten

- Hauptfarbe
- Nebenfarbe
- Akzentfarbe
- Kontrastfarbe
- Metallfarbe
- Farbverlauf

### 10.2 Farbbeschreibung

Empfohlen:

- einfache Grundfarbe zuerst nennen
- bei Bedarf Nuance ergänzen
- Lichtbedingungen berücksichtigen

Beispiele:

- „schwarz“
- „dunkelblau / navy“
- „olivgrün / khaki“
- „hellgrau“
- „rotbraun“

Tags:

- `Farbe_schwarz`
- `Farbe_dunkelblau`
- `Farbe_olivgruen`
- `Farbe_grau`

---

## 11. Muster und Oberflächenbilder

| Muster | Beschreibung |
|---|---|
| uni | einfarbig |
| kariert | Karomuster |
| gestreift | Linienmuster |
| floral | Blumen-/Pflanzenmuster |
| abstrakt | freie, nicht gegenständliche Muster |
| meliert | gemischte Farbfasern |
| strukturiert | Muster durch Webung/Material |
| Fischgrat | V-förmige Webstruktur |
| Print | aufgedrucktes Motiv |
| Logo-Muster | wiederholtes Logo |

Tags:

- `Muster_uni`
- `Muster_kariert`
- `Muster_gestreift`
- `Muster_floral`
- `Muster_Fischgrat`

---

## 12. Material- und Texturhinweise

### 12.1 Textur

- glatt
- rau
- grob gewebt
- fein gewebt
- gerippt
- gestrickt
- flauschig
- glänzend
- matt
- transparent
- steif
- fließend

### 12.2 Materialeindruck

Formulierungen:

- „wirkt wie Denim“
- „Leder- oder Kunstlederoptik“
- „strickartig“
- „baumwollartig“
- „funktionales Synthetikmaterial möglich“

Tags:

- `Material_Denim`
- `Material_Lederoptik_moeglich`
- `Material_Strick`
- `Material_Baumwolle_moeglich`
- `Textur_glaenzend`
- `Textur_matt`

---

## 13. Passform und Silhouette

### 13.1 Passform

- sehr eng
- eng / körpernah
- normal
- locker
- oversized
- unklar

### 13.2 Silhouette

- gerade
- tailliert
- kastig
- weich fallend
- voluminös
- schmal zulaufend
- ausgestellt
- A-Linie
- cropped
- lang

Tags:

- `Passform_koerpernah`
- `Passform_normal`
- `Passform_locker`
- `Passform_oversized`
- `Silhouette_tailliert`
- `Silhouette_gerade`

---

## 14. Zustand und Gebrauchsspuren

Mögliche sichtbare Hinweise:

- Falten / Knitter
- Abrieb
- Pilling
- Flecken
- Verfärbungen
- Ausbleichungen
- Risse
- Löcher
- lose Fäden
- verformte Kanten
- abgetretene Schuhsohlen
- Kratzer auf Leder/Kunstleder

Formulierungen:

- „gebraucht, aber gepflegt wirkend“
- „keine deutlichen Schäden sichtbar“
- „Zustand nur eingeschränkt beurteilbar“
- „sichtbare Knitterfalten, aber keine klaren Beschädigungen“

Tags:

- `Zustand_gepflegt_wirkend`
- `Zustand_gebraucht`
- `Zustand_Beschaedigung_sichtbar`
- `Zustand_unklar`

---

## 15. Schuhmerkmale

Zu erfassen:

- Schuhart: Sneaker, Loafer, Slipper, Stiefel, Stiefelette, Sandale, Pumps
- Farbe
- Materialeindruck
- Schaftlänge
- Sohle: flach, dick, Profilsohle, helle Sohle
- Verschluss: Schnürung, Reißverschluss, Slip-on, Schnalle
- Zehenform: rund, spitz, eckig
- Absatz: flach, niedrig, hoch, Blockabsatz
- Zustand: sauber, getragen, abgenutzt

Tags:

- `Schuhe_Sneaker`
- `Schuhe_Loafer`
- `Schuhe_Stiefel`
- `Sohle_hell`
- `Schuhverschluss_SlipOn`

---

## 16. Accessoire-Merkmale

### 16.1 Taschen

- Handtasche
- Umhängetasche
- Rucksack
- Clutch
- Portemonnaie
- Materialeindruck
- Riemen / Griff
- Verschluss
- Größe

### 16.2 Schals und Tücher

- Schal
- Halstuch
- Fransenschal
- Seidentuch / satinartiges Tuch
- Volumen
- Muster
- Wickelart

### 16.3 Schmuck

- Ring
- Halskette
- Armband
- Uhr
- Ohrringe
- Brosche
- Metallfarbe
- dezent / auffällig

Tags:

- `Accessoire_Schal`
- `Accessoire_Halstuch`
- `Accessoire_Tasche`
- `Schmuck_Ring`
- `Schmuck_Halskette`

---

## 17. Mindestcheckliste je Objekt

Vor Abschluss prüfen:

- [ ] Objektart benannt
- [ ] Kleidungsgruppe benannt
- [ ] Farbe beschrieben
- [ ] Materialeindruck vorsichtig formuliert
- [ ] sichtbare Details genannt
- [ ] Passform/Schnitt beschrieben, falls möglich
- [ ] Zustand beschrieben, falls sichtbar
- [ ] Unsicherheiten genannt
- [ ] Tags erzeugt
