# Email Template voor Klant - Open Dagen Slide Generator

---

**Onderwerp:** Open Dagen Slide Generator - Testversie gereed voor gebruik

---

Beste [Naam Klant],

Hierbij stuur ik je de **Open Dagen Slide Generator** applicatie. De tool is klaar voor gebruik en ik heb een aantal belangrijke punten voor je op een rijtje gezet.

---

## 📦 Wat zit erbij?

1. **app.exe** - De applicatie (dubbelklik om te starten, geen installatie nodig)
2. **user_config.json** - Bestand om kleuren, titels en achtergrond aan te passen
3. **USER_CONFIG_README.md** - Uitgebreide handleiding voor het aanpassen van instellingen
4. **estee-janssens-zni0zgb3bkQ-unsplash.jpg** - Achtergrondafbeelding (optioneel)

---

## ✅ Wat kan de applicatie?

- ✨ Automatisch landscape slides (1920×1080) en/of portrait slides (1080×1920) genereren
- 📊 Verwerkt MBO en HBO CSV bestanden
- 🎨 Volledig aanpasbare kleuren via user_config.json
- 📝 Automatische tekstafbreking over 2 regels indien nodig
- 🔄 **NIEUW:** Automatisch extra slides maken als er te veel items zijn
- 🖼️ Optionele achtergrondafbeelding met instelbare transparantie

---

## 🚀 Snel Starten

1. **Plaats app.exe** in een map naar keuze
2. **Dubbelklik op app.exe** om de applicatie te starten
3. **Selecteer je CSV bestand**
4. **Kies output locatie** (standaard: Desktop)
5. **Klik op "Genereer Slides"**

Klaar! De slides worden automatisch gegenereerd. 🎉

---

## 📋 CSV Bestand Vereisten

### ⚠️ BELANGRIJK: De CSV moet de juiste structuur hebben

#### Voor **MBO** CSV bestanden:
De volgende kolommen zijn **verplicht**:
- `Datum` - Datum van het evenement (bijvoorbeeld: "vrijdag 16 januari 2026")
- `Opleiding` - Naam van de instelling/opleiding
- `Locatie` - Locatie van het evenement
- `Wat te doen?` - Type evenement (bijvoorbeeld: "Open dag")

**Voorbeeld MBO rij:**
```
Datum,Opleiding,Locatie,Wat te doen?
vrijdag 16 januari 2026,Landstede MBO,Rechterland,Open dag
```

#### Voor **HBO/UNI** CSV bestanden:
De volgende kolommen zijn **verplicht**:
- `Datum` - Datum van het evenement
- `Opleiding` - Naam van de instelling/opleiding
- `Wat te doen?` - Type evenement
- `Locatie` - (Mag leeg zijn, wordt niet getoond op HBO slides)

**Voorbeeld HBO rij:**
```
Datum,Opleiding,Wat te doen?,Locatie
19 december,Universiteit Utrecht,Discovery Day,Utrecht
```

### 📝 Extra Tips voor CSV:
- ✅ Gebruik **komma's** als scheidingsteken
- ⚠️ **De eerste kolom is belangrijk** voor detectie:
  - MBO: Eerste kolom moet **"Datum"** zijn
  - HBO: Eerste kolom moet **"Wat te doen?"** zijn
- ✅ De applicatie detecteert **automatisch** of het MBO of HBO data is
- ✅ Datums worden automatisch netjes geformatteerd
- ✅ Items worden automatisch gesorteerd op datum

---

## ⚙️ Instellingen in de Applicatie

### Checkboxes:
- **☑️ Genereer landscape slides** - Voor horizontale schermen (1920×1080)
- **☑️ Genereer portrait slides** - Voor verticale schermen (1080×1920)
- **☑️ Automatisch extra slides maken voor overflow items** - *NIEUW!*
  - ✅ **AAN (aanbevolen):** Als er te veel items zijn, worden automatisch extra slides gemaakt
  - ❌ **UIT:** Alleen de items die passen worden getoond

### Max items per slide:
- Standaard: **12 items**
- Bereik: **5 tot 20 items**
- 💡 **Tip:** Begin met 12 en pas aan als dat nodig is

---

## 🎨 Kleuren en Styling Aanpassen

Je kunt alle kleuren, titels en de achtergrond aanpassen via het **user_config.json** bestand.

### Stap 1: Open user_config.json
- Open het bestand met Kladblok of een andere teksteditor

### Stap 2: Pas instellingen aan
Uitgebreide uitleg staat in **USER_CONFIG_README.md**, maar hier de belangrijkste:

#### Kleuren aanpassen:
```json
"colors": {
  "mbo_date_color": "#FF7D00",        ← Oranje voor MBO datum headers
  "hbo_date_color": "#C7EF95",        ← Groen voor HBO datum headers
  "event_box_color": "#000000",       ← Zwart voor evenement blokken
  "background_color": "#FAFAFA"       ← Lichte achtergrond
}
```

💡 **Tip:** Gebruik een online color picker (google: "color picker") voor hex codes

#### Titels aanpassen:
```json
"titles": {
  "mbo": "Open dagen mbo: ontdek wat bij jou past!",
  "hbo": "Open dagen: ontdek wat bij jou past!"
}
```

#### Achtergrondafbeelding:
```json
"background_image": {
  "enabled": true,                    ← Zet op false om uit te schakelen
  "path": "jouw-afbeelding.jpg",     ← Naam van je afbeelding
  "opacity": 0.3                      ← Transparantie (0.0 = onzichtbaar, 1.0 = volledig zichtbaar)
}
```

### Stap 3: Sla op en herstart de app
- Wijzigingen worden meteen toegepast bij de volgende generatie

---

## 🧪 Testen - Waar op te letten

### 1. **Test met beide CSV bestanden**
- [ ] MBO CSV bestand verwerken
- [ ] HBO CSV bestand verwerken
- [ ] Controleer of alle items correct worden weergegeven

### 2. **Check de output**
- [ ] Zijn de kleuren correct?
- [ ] Zijn de datums netjes geformatteerd?
- [ ] Is de tekst goed leesbaar?
- [ ] Staan alle items op de slides? (geen data verlies)

### 3. **Test overflow handling**
- [ ] Voeg meer dan 12-14 items toe aan je CSV
- [ ] Controleer of er automatisch extra slides worden gemaakt
- [ ] Test met checkbox UIT: worden overflow items genegeerd?

### 4. **Test aanpassingen**
- [ ] Pas een kleur aan in user_config.json
- [ ] Genereer opnieuw en controleer of de kleur is veranderd
- [ ] Pas de titel aan en controleer

### 5. **Test verschillende scenario's**
- [ ] Alleen landscape genereren
- [ ] Alleen portrait genereren
- [ ] Beide genereren
- [ ] Verschillende aantallen items per slide (5, 10, 15, 20)

---

## ❓ Veelvoorkomende Vragen

### **Q: De applicatie start niet / geeft een foutmelding**
**A:** Controleer of:
- Je Windows Defender/Antivirus de app niet blokkeert
- user_config.json in dezelfde map staat als app.exe
- Je administrator rechten hebt (rechtermuisklik > "Als administrator uitvoeren")

### **Q: Mijn CSV wordt niet herkend**
**A:** Controleer of:
- De vereiste kolommen aanwezig zijn (zie "CSV Bestand Vereisten" hierboven)
- Het bestand eindigt op `.csv`
- Je komma's gebruikt als scheidingsteken (niet puntkomma's)

### **Q: De kleuren zijn niet mooi / leesbaar**
**A:** 
- Pas de kleuren aan in user_config.json
- Gebruik contrast: donkere tekst op lichte achtergrond of omgekeerd
- Test met verschillende opacity voor de achtergrondafbeelding (0.2 - 0.4 werkt vaak goed)

### **Q: Er passen te weinig/te veel items op een slide**
**A:**
- Pas "Max items per slide" aan in de applicatie (5-20)
- Of: schakel "Automatisch extra slides maken" in/uit

### **Q: Ik wil de achtergrondafbeelding vervangen**
**A:**
- Plaats je eigen afbeelding in dezelfde map als app.exe
- Pas de "path" aan in user_config.json (bijvoorbeeld: "mijn-foto.jpg")
- Sla op en genereer opnieuw

---

## 📞 Feedback en Vragen

Ik hoor graag je bevindingen! Let vooral op:
- ✅ **Werkt alles zoals verwacht?**
- 🐛 **Zijn er bugs of vreemde dingen?**
- 💡 **Mis je functionaliteit?**
- 🎨 **Zijn de standaard kleuren/layout goed?**

Stuur me gerust:
- Screenshots van gegenereerde slides
- Eventuele foutmeldingen
- Suggesties voor verbeteringen

---

## 📌 Checklist voor eerste test

- [ ] App.exe gedownload en uitgepakt
- [ ] CSV bestand voorbereid met correcte kolommen
- [ ] Applicatie gestart en CSV geselecteerd
- [ ] Output locatie gekozen
- [ ] Eerste slides gegenereerd
- [ ] Resultaat bekeken
- [ ] Eventuele aanpassingen in user_config.json gedaan
- [ ] Opnieuw gegenereerd met nieuwe instellingen
- [ ] Feedback gestuurd

---

Veel succes met testen! Ik ben benieuwd naar je feedback. 🚀

Met vriendelijke groet,

[Jouw naam]

---

**PS:** Het **user_config.json** bestand en de **achtergrondafbeelding** moeten in **dezelfde map** staan als app.exe voor correct functioneren van de applicatie.
