# Changelog - Verbeteringen December 2024

## 🎉 Overzicht Wijzigingen

Deze sessie hebben we verschillende belangrijke verbeteringen doorgevoerd om de slide generator robuuster en gebruiksvriendelijker te maken.

---

## 1. ✨ Automatische Overflow Handling (HOOFDFEATURE)

### Probleem
Wanneer een slide meer items bevatte dan er ruimte was (bijvoorbeeld 12 items waarvan er maar 11 pasten), werden de overige items gewoon **overgeslagen en verdwenen**. Dit betekende dat informatie verloren ging zonder waarschuwing.

**Voorbeeld:**
- HBO CSV: 12 items, 11 date groups → Slechts 11 items gerenderd, **laatste item verdween** ❌
- MBO CSV: 14 items, 7 date groups → Past perfect op 1 slide ✅

### Oplossing
We hebben een **intelligente overflow handling** geïmplementeerd:

#### Hoe het werkt:
1. De render functies (`_render_single_column()` en `_render_two_columns()`) **detecteren** welke items niet passen
2. In plaats van deze te skippen met `break`, worden ze **opgeslagen** in een `overflow_items` lijst
3. De `render_slide()` functie retourneert nu `(image, overflow_items)` 
4. De `render_slides()` functie controleert of er overflow is en **creëert automatisch een nieuwe slide**

#### Slimme Features:
- **Per orientation**: Landscape en portrait worden apart verwerkt
  - Als landscape overflow heeft maar portrait niet → alleen extra landscape slide
  - Als beide overflow hebben → extra slides voor beide orientations
- **Gebruiker controle**: Nieuwe checkbox in de GUI om dit aan/uit te zetten
  - ✅ AAN (standaard): Maak automatisch extra slides voor overflow items
  - ❌ UIT: Negeer overflow items (oude gedrag)

#### Resultaat:
```
HBO bestand (12 items):
✅ Landscape: 2 slides (1 origineel + 1 voor overflow)  
✅ Portrait: 1 slide (alles past!)
📊 Output: 3 bestanden in plaats van 2
```

**Geen data verlies meer!** 🎉

---

## 2. 🎨 Consistente Marges/Padding in Tekstblokken

### Probleem
Blokken met **1 regel tekst** hadden **meer verticale ruimte** (grotere marges) boven/onder de tekst dan blokken met **2 regels tekst**. Dit zag er inconsistent en niet professioneel uit.

**Visueel:**
```
┌─────────────────────────────┐
│  VEEL RUIMTE                │  ← 1 regel: veel ruimte
│  Landstede MBO: Open dag    │
│  VEEL RUIMTE                │
└─────────────────────────────┘

┌─────────────────────────────┐
│ WEINIG RUIMTE               │  ← 2 regels: weinig ruimte
│ mbo Menso Alting Zwolle:    │
│ Open dag, Hoofdlocatie      │
│ WEINIG RUIMTE               │
└─────────────────────────────┘
```

### Oplossing
We hebben twee wijzigingen doorgevoerd:

#### A. Dynamische Blok Hoogte
- Nieuwe functie `_calculate_block_height()` die de optimale hoogte berekent
- 1-regel blokken: basis hoogte (64px)
- 2-regel blokken: **+22px extra** om dezelfde marges te behouden
- Wordt automatisch toegepast bij het renderen van elk item

#### B. Verbeterde Verticale Centrering
- Gebruik van **vaste line spacing** (4px tussen regels)
- Totale tekstblok wordt gecentreerd met formule:
  ```
  top_margin = (block_height - total_text_height) / 2
  ```
- **Dezelfde berekening** voor 1 en 2 regels

#### Resultaat:
Nu hebben alle blokken **consistent** dezelfde verticale ruimte boven/onder de tekst, ongeacht het aantal regels! ✨

---

## 3. 📝 Slimme Tekstafbreking

### Probleem
Teksten braken af op **onlogische plekken**, waardoor het moeilijk te lezen was:
- ❌ "mbo Menso Alting" op regel 1, "Zwolle: Open dag, Hoofdlocatie" op regel 2
- ❌ "SVO vakopleiding food: Open" op regel 1, "dag, SVO Zwolle, Spui" op regel 2

### Oplossing
Verbeterde `_balanced_wrap()` functie met **natuurlijke breekpunten**:

#### Prioriteit 1: Split op `:` of `,`
```python
# Voor tekst zoals: "Institution: Event, Location"
# Probeer eerst te splitsen op : of ,
line1 = "mbo Menso Alting Zwolle:"
line2 = "Open dag, Hoofdlocatie"
```

#### Prioriteit 2: Vermijd splitsen van veelvoorkomende zinsdelen
- "open dag", "open dagen"
- "voorlichtings avond"
- "studie keuze"
- etc.

#### Prioriteit 3: Gebalanceerde verdeling
- Als bovenstaande niet lukt, verdeel tekst zo **gelijkmatig mogelijk** over beide regels

#### Resultaat:
Teksten breken nu af op **logische punten**, waardoor slides professioneler en beter leesbaar zijn! 📖

---

## 4. ⚙️ Nieuwe GUI Checkbox: Overflow Handling

### Toevoeging
Nieuwe checkbox in de gebruikersinterface:

```
☑️ Genereer landscape slides (1920×1080)
☑️ Genereer portrait slides (1080×1920)
☑️ Automatisch extra slides maken voor overflow items  ← NIEUW!

Max items per slide: [12]
```

### Functionaliteit:
- **Aangevinkt** (standaard): Items die niet passen krijgen automatisch een nieuwe slide
- **Uitgevinkt**: Items die niet passen worden genegeerd (oude gedrag)
- Werkt per orientation (landscape en portrait apart)

### Gebruiksvriendelijk:
De gebruiker heeft nu **volledige controle** zonder code te hoeven aanpassen! 🎛️

---

## 5. 🏗️ Architectuur Behouden

### Belangrijk
Alle verbeteringen zijn doorgevoerd **zonder de bestaande architectuur te breken**:

✅ **Transform.py** blijft verantwoordelijk voor data verwerking en slide indeling  
✅ **Render.py** blijft verantwoordelijk voor het tekenen van slides  
✅ **Config.py** blijft verantwoordelijk voor instellingen  
✅ **User_config.json** blijft werken voor kleuren, achtergronden en titels  

### Backward Compatible
Alle bestaande functionaliteit werkt nog steeds zoals voorheen! 👍

---

## 📦 Deliverables

1. ✅ **app.exe** - Nieuwe executable met alle verbeteringen
2. ✅ **Broncode** - Volledig gedocumenteerd en getest
3. ✅ **USER_CONFIG_README.md** - Duidelijke uitleg hoe alles werkt
4. ✅ **Test bestanden** - Geverifieerd met MBO en HBO CSV bestanden

---

## 🧪 Getest met:

### MBO CSV (14 items, 7 date groups)
- ✅ Landscape: 1 slide (alles past)
- ✅ Portrait: 1 slide (alles past)
- ✅ Consistente marges
- ✅ Slimme tekstafbreking

### HBO CSV (12 items, 11 date groups)
- ✅ Landscape: 2 slides (overflow gedetecteerd)
- ✅ Portrait: 1 slide (alles past)
- ✅ Geen data verlies
- ✅ Automatische overflow handling werkt perfect

---

## 🎯 Conclusie

De slide generator is nu:
- ✨ **Robuuster** - geen data verlies meer bij overflow
- 🎨 **Professioneler** - consistente marges en slimme tekstafbreking
- ⚙️ **Flexibeler** - gebruiker kan overflow behavior zelf bepalen
- 📱 **Gebruiksvriendelijker** - checkbox in plaats van config files aanpassen

**Alle doelen bereikt!** 🎉

---

*Laatst bijgewerkt: December 18, 2024*
