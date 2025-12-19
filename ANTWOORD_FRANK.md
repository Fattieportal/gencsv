# Antwoord op feedback Frank

---

**Aan:** Frank  
**Van:** Aimane (via Gslik)  
**Onderwerp:** Re: Aanpassingen Open Dagen Slide Generator  
**Datum:** 17 december 2025

---

Hoi Frank,

Hartelijk dank voor je uitgebreide feedback! Ik heb alle punten verwerkt en hieronder vind je de antwoorden op je vragen en een overzicht van alle aanpassingen.

## Beantwoording van je vragen

### 1. Lettertype en corps
**Vraag:** _"Welk lettertype en welk corps gebruik je?"_

**Antwoord:** 

**Wat we gebruikten:**
- Lettertype: Open Sans Bold ✓ (correct)
- Titel: Corps 40 ✓ (correct)
- Data headers: Corps 28 (landscape) / 26 (portrait) ❌ (te klein)
- Opleidingen: Corps 21 (landscape) / 19 (portrait) ❌ (te klein)

**Wat we nu gebruiken:**
- Lettertype: **Open Sans Bold** ✓ (ongewijzigd)
- **Titel (kop):** Corps 40 ✓ (ongewijzigd)
- **Data headers (groene/oranje balken):** Corps 30 ✓ (aangepast van 28/26)
- **Opleidingen/locaties (zwarte blokjes):** Corps 20 ✓ (aangepast van 21/19)

Deze waardes komen nu precies overeen met jouw specificaties.

---

### 2. Multi-line blokjes met gelijke zwarte ruimte
**Vraag:** _"In de zwarte blokjes met twee regels moet boven en onder net zoveel zwart komen als bij een blokje met 1 regel tekst"_

**Wat er gebeurde:**
Bij 2 regels tekst was de line-height multiplier (1.85×) zo ingesteld dat de tekst té veel ruimte tussen de regels had. Hierdoor was er **meer zwart boven** de tekst dan eronder, wat visueel ongelijk oogde vergeleken met 1-regel blokjes.

**Wat we hebben aangepast:**
✅ Spacing-logica volledig herschreven met dynamische verdeling:
- Bij **1 regel**: tekst verticaal gecentreerd met gelijke margin boven/onder
- Bij **2 regels**: de regels worden evenredig verdeeld met automatische berekening van line-spacing, zodat top-margin = bottom-margin

**Resultaat:**  
Alle zwarte blokjes hebben nu dezelfde **hoogte** en **exact dezelfde hoeveelheid zwart** boven en onder de tekst, ongeacht of het 1 of 2 regels zijn. De tekst vult de beschikbare ruimte perfect op.

---

### 3. Logische afbrekingen in landscape
**Vraag:** _"In de landscape slide: de afbrekingen zijn onlogisch en onduidelijk: 'Open' en op de volgende regel 'dag'"_

**Wat er gebeurde:**
Het oude word-wrap algoritme gebruikte een "balanced" strategie die puur op tekstbreedte werkte. Het splitste tekst waar het mathematisch het best paste, zonder te kijken naar betekenis. Resultaat: 
```
Landstede MBO - Open
dag - Rechterland
```
Dit is verwarrend om te lezen.

**Wat we hebben aangepast:**
✅ Slimme word-wrap met **phrase protection** geïmplementeerd:
- Het algoritme herkent nu veelvoorkomende begrippen die bij elkaar horen
- **Beschermde phrases:** "Open dag/dagen", "Meelopen dag/dagen", "Voorlichtings avond", "Info avond", "Studie keuze", "Kennismaken", etc.
- Bij het zoeken naar een split-punt **slaat het systeem** splitpunten over die deze phrases zouden breken
- De tekst wordt nog steeds balanced verdeeld, maar nu met logische afbrekingen

**Resultaat:**  
```
Landstede MBO: Open dag,
Rechterland
```
Veel leesbaarder en logischer!

---

### 4. Format aanpassing: dubbele punt en komma
**Vraag:** _"Ik denk dat het duidelijker is als we het zo doen, in plaats van de streepjes: Landstede MBO: Open dag, Rechterland"_

**Wat we gebruikten:**
```
MBO format: {institution} - {event_type} - {location}
Voorbeeld:  Landstede MBO - Open dag - Rechterland

HBO format: {institution} - {event_type}
Voorbeeld:  TU Delft - Open dag
```

**Wat we nu gebruiken:**
```
MBO format: {institution}: {event_type}, {location}
Voorbeeld:  Landstede MBO: Open dag, Rechterland

HBO format: {institution}: {event_type}
Voorbeeld:  TU Delft: Open dag
```

**Waarom beter:**
- Dubbele punt (`:`) geeft duidelijk aan dat de opleiding het "onderwerp" is
- Komma (`,`) scheidt details op een natuurlijkere manier
- Streepjes (` - `) zijn te zwaar en maken tekst drukker
- Het nieuwe format is intuïtiever om te lezen

---

### 5. Configureerbaar maken van kleuren, achtergrond en tekst
**Vraag:** _"Ik wil de kleuren van de blokjes (oranje, groen en zwart) en de achtergrondafbeelding zelf kunnen aanpassen, zodat gebruikers direct zien dat het een update is. Ook wil ik de tekst 'Open dagen mbo: ontdek wat bij jou past!' kunnen aanpassen."_

**Wat de situatie was:**
Alle instellingen zaten **hardcoded** in de applicatie:
- Kleuren waren vast ingesteld in `config.py` (oranje #FF7D00, groen #C7EF95, zwart #000000)
- Achtergrondafbeelding was vast: `estee-janssens-zni0zgb3bkQ-unsplash.jpg`
- Titeltekst was vast in de code: "Open dagen mbo: ontdek wat bij jou past!"
- Om iets te wijzigen moest de **hele applicatie opnieuw gecompileerd** worden
- Gebruikers hadden geen manier om zelf aanpassingen te doen

**Wat we hebben gewijzigd:**
✅ **Volledig extern configuratiesysteem gebouwd**

Ik heb een extern configuratiebestand gemaakt: **`user_config.json`**

Dit bestand staat **naast de .exe** en kan met elke teksteditor (zoals Kladblok) worden aangepast **zonder hercompilatie**. De applicatie leest dit bestand bij elke start opnieuw in.

#### Wat kun je aanpassen?

**Kleuren:**
```json
"colors": {
  "mbo_date_color": "#FF7D00",           // Oranje voor MBO data-headers
  "hbo_date_color": "#C7EF95",           // Groen voor HBO data-headers  
  "event_box_color": "#000000",          // Zwart voor opleiding-blokjes
  "text_color_on_mbo": "#FFFFFF",        // Wit op oranje
  "text_color_on_hbo": "#000000",        // Zwart op groen
  "text_color_on_black": "#FFFFFF",      // Wit op zwart
  "background_color": "#FAFAFA"          // Achtergrondkleur (lichtgrijs)
}
```

**Achtergrondafbeelding:**
```json
"background_image": {
  "enabled": true,                       // Zet op false om uit te schakelen
  "path": "jouw-achtergrond.jpg",        // Naam van je afbeelding (naast .exe)
  "opacity": 0.3                         // Transparantie (0.0 - 1.0)
}
```

**Titelteksten:**
```json
"titles": {
  "mbo": "Open dagen mbo: ontdek wat bij jou past!",
  "hbo": "Open dagen: ontdek wat bij jou past!"
}
```

#### Hoe werkt het in de praktijk?

1. **Kleuren wijzigen:** Pas de hex-codes aan in `user_config.json` (bijvoorbeeld `#FF0000` voor rood)
2. **Achtergrond vervangen:** Plaats je eigen `.jpg` bestand naast de .exe en pas de `"path"` aan
3. **Titel aanpassen:** Verander de tekst bij `"mbo"` of `"hbo"`
4. **Opslaan en herstarten:** De .exe leest het bestand bij elke start opnieuw in

Er zit ook een **USER_CONFIG_README.md** bij de .exe met uitgebreide uitleg en voorbeelden.

---

## Samenvatting van alle wijzigingen

| # | Punt | Status |
|---|------|--------|
| 1 | Lettertype Open Sans, corps 40/30/20 | ✅ Toegepast |
| 2 | Multi-line blokjes met gelijke zwarte ruimte | ✅ Opgelost |
| 3 | Logische afbrekingen (geen "Open" + "dag" split) | ✅ Geïmplementeerd |
| 4 | Format: dubbele punt en komma i.p.v. streepjes | ✅ Aangepast |
| 5 | Configureerbaar: kleuren, achtergrond, titel | ✅ Volledig werkend |

---

## Technische details

**Wat is er aangepast:**
- Font sizes gecorrigeerd naar corps 40 (titel), 30 (data), 20 (events)
- Multi-line spacing algoritme volledig herschreven voor gelijke verdeling
- Intelligent word-wrapping met phrase-protection voor veelvoorkomende begrippen
- CSV format mapping gewijzigd van streepjes naar dubbelpunt + komma
- Externe configuratie via `user_config.json` met hot-reload functionaliteit
- File chooser verbeterd: start nu in Downloads folder i.p.v. "Deze PC"

**Bestanden in de distributie:**
```
dist/
├── app.exe                          (Hoofdapplicatie)
├── user_config.json                 (Configuratiebestand - aanpasbaar!)
├── estee-janssens-zni0zgb3bkQ-unsplash.jpg  (Standaard achtergrond)
└── USER_CONFIG_README.md            (Handleiding voor configuratie)
```

---

## Testen

Alle wijzigingen zijn getest met:
- ✅ MBO CSV (14 items, 7 date groups)
- ✅ Landscape output (1920×1080)
- ✅ Portrait output (1080×1920)
- ✅ Multi-line teksten (correct spacing)
- ✅ Configuratie wijzigingen (kleuren, titel, achtergrond)

---

## Volgende stappen

De nieuwe `.exe` is klaar en staat in de `dist` folder. Je kunt deze direct testen:

1. Open `dist/app.exe`
2. Selecteer een CSV bestand (file chooser start in Downloads)
3. Bekijk de gegenereerde slides
4. **Optioneel:** Pas `user_config.json` aan om kleuren/titel/achtergrond te wijzigen en draai opnieuw

Als je nog wijzigingen wilt of als er iets niet helemaal goed is, hoor ik het graag!

---

Met vriendelijke groet,

**Aimane** (via Gslik)

---

_P.S. Alle wijzigingen zijn backwards compatible - bestaande CSV's werken zonder aanpassingen._
