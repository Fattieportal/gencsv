# Gebruikersconfiguratie - Open Dagen Slide Generator

## Configureerbare instellingen

Na het bouwen van de .exe kun je eenvoudig de volgende instellingen aanpassen **zonder opnieuw te compileren**:

### 📁 Bestand: `user_config.json`

Dit bestand moet in **dezelfde map** staan als de .exe file.

---

## ⚙️ Configuratie Opties

### 1. **Kleuren**
Pas de kleuren aan in hexadecimaal formaat (#RRGGBB):

```json
"colors": {
  "mbo_date_color": "#FF7D00",        // Oranje voor MBO datum headers
  "hbo_date_color": "#C7EF95",        // Groen voor HBO datum headers  
  "event_box_color": "#000000",       // Zwart voor event blokken
  "text_color_on_mbo": "#FFFFFF",     // Witte tekst op oranje (MBO)
  "text_color_on_hbo": "#000000",     // Zwarte tekst op groen (HBO)
  "text_color_on_black": "#FFFFFF",   // Witte tekst op zwarte blokken
  "background_color": "#FAFAFA"       // Achtergrondkleur van de slide
}
```

### 2. **Achtergrondafbeelding**
```json
"background_image": {
  "enabled": true,                               // true = afbeelding aan, false = uit
  "path": "estee-janssens-zni0zgb3bkQ-unsplash.jpg",  // Bestandsnaam (naast .exe)
  "opacity": 0.3                                 // Transparantie (0.0 - 1.0)
}
```

**Let op:** Plaats je eigen achtergrondafbeelding in dezelfde map als de .exe en pas de `"path"` aan naar de bestandsnaam.

### 3. **Titel Teksten**
```json
"titles": {
  "mbo": "Open dagen mbo: ontdek wat bij jou past!",
  "hbo": "Open dagen: ontdek wat bij jou past!"
}
```

---

## 📝 Voorbeeld: Kleuren aanpassen

Stel je wilt:
- **Paarse** datum headers voor MBO: `#8B00FF`
- **Blauwe** achtergrond: `#E3F2FD`

Wijzig in `user_config.json`:
```json
{
  "colors": {
    "mbo_date_color": "#8B00FF",
    "hbo_date_color": "#C7EF95",
    "event_box_color": "#000000",
    "text_color_on_mbo": "#FFFFFF",
    "text_color_on_hbo": "#000000",
    "text_color_on_black": "#FFFFFF",
    "background_color": "#E3F2FD"
  },
  ...
}
```

**Sla op en start de .exe opnieuw** - de nieuwe kleuren worden gebruikt!

---

## 🎨 Handige Kleur Tools

- [HTML Color Picker](https://www.google.com/search?q=color+picker)
- [Coolors.co](https://coolors.co/) - Kleurenpalet generator

---

## ⚠️ Belangrijk

1. **JSON syntax:** Let op komma's en aanhalingstekens - een fout in het JSON bestand zorgt dat de standaard instellingen gebruikt worden
2. **Bestandslocatie:** `user_config.json` moet in **dezelfde map** staan als de .exe
3. **Achtergrondafbeelding:** Ook deze moet in dezelfde map als de .exe staan
4. **Wijzigingen toepassen:** Herstart de applicatie na het aanpassen van `user_config.json`

---

## 🔄 Standaard instellingen herstellen

Verwijder of hernoem `user_config.json` - de applicatie gebruikt dan automatisch de ingebouwde standaard instellingen.
