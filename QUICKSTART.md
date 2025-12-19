# OPEN DAGEN SLIDE GENERATOR - SNEL START GIDS

## ✅ Wat is er klaar?

Je hebt nu een complete, werkende applicatie met:

✓ **Volledige Python implementatie** (5 modules + config)
✓ **Tkinter GUI** - gebruiksvriendelijke interface
✓ **CSV parsing** - automatische detectie van MBO vs HBO formaat
✓ **Data transformatie** - Nederlandse datum formatting, groepering
✓ **Afbeelding rendering** - landscape (1920×1080) + portrait (1080×1920)
✓ **Configureerbaar** - alle kleuren, fonts, layout via config.py
✓ **Getest** - beide CSV voorbeelden werken perfect!

## 📁 Project Bestanden

```
Calender Generator/
├── app.py              ← START HIER (of dubbel-klik na EXE build)
├── parser.py           ← CSV parsing logica
├── transform.py        ← Data cleaning & groepering
├── render.py           ← Afbeelding generator
├── config.py           ← ⚙️ ALLE INSTELLINGEN HIER
├── test.py             ← Test zonder GUI
├── requirements.txt    ← Python packages
├── BUILD.txt           ← EXE build instructies
├── README.md           ← Volledige documentatie
└── fonts/              ← Open Sans fonts (optioneel)
```

## 🚀 Gebruik Nu (Development Mode)

### Optie 1: Met GUI
```powershell
python app.py
```

### Optie 2: Test Script (CLI)
```powershell
python test.py "pad\naar\jouw\bestand.csv"
```

## 📦 Bouw Standalone EXE

### Stap 1: Download Open Sans Font (OPTIONEEL)
- Ga naar: https://fonts.google.com/specimen/Open+Sans
- Download en pak uit
- Plaats in `fonts/` folder:
  - OpenSans-Regular.ttf
  - OpenSans-Bold.ttf

### Stap 2: Bouw EXE
```powershell
# MET fonts (aanbevolen)
pyinstaller --onefile --windowed --name "OpenDagenGenerator" --add-data "fonts;fonts" app.py

# ZONDER fonts (gebruikt Arial)
pyinstaller --onefile --windowed --name "OpenDagenGenerator" app.py
```

### Stap 3: Vind je EXE
```
dist\OpenDagenGenerator.exe  ← DEZE KUN JE DELEN!
```

## ⚙️ Belangrijke Configuratie

Open `config.py` om aan te passen:

### Kleuren
```python
COLORS = {
    'green': '#C7EF95',    # HBO datum headers
    'orange': '#FF7D00',   # MBO datum headers
}
```

### HBO Banner (aan/uit)
```python
HBO_BANNER = {
    'enabled': True,  # ← Zet op False om uit te schakelen
    'text': '15 januari: deadline aanmelden...',
}
```

### Max items per slide
```python
DATA = {
    'max_items_per_slide': 14,  # ← Pas aan naar wens (5-20)
}
```

### Font groottes
```python
FONTS = {
    'sizes': {
        'date_header': 40,     # Datum headers
        'institution': 28,     # Instelling blokken
    }
}
```

## 🎯 Hoe Werkt Het?

### Automatische Detectie
De app herkent automatisch:
- **MBO format**: `Datum | Opleiding | Locatie | Wat te doen?`
- **HBO format**: `Wat te doen? | Opleiding | Datum | Locatie`

### Output Format
- **MBO**: `[Opleiding] - [Type] - [Locatie]`
- **HBO**: `[Opleiding] - [Type]` (geen locatie)

### Datum Handling
- "vrijdag 16 januari 2026" → "Vrijdag 16 januari"
- "19 december" → "Dinsdag 19 december"
- "15 december t/m 13 november 2026" → "Maandag 15 december" (alleen start)

## ✅ Getest met Jouw Voorbeelden

### MBO CSV (Overijssel.mbo.januari.csv)
✓ 14 items geparsed
✓ 7 datum groepen
✓ 1 slide gegenereerd (landscape + portrait)
✓ Oranje headers ✓ Locatie getoond ✓

### HBO CSV (Open dagen hbo.uni.csv)
✓ 12 items geparsed
✓ 11 datum groepen
✓ 1 slide gegenereerd (landscape + portrait)
✓ Groene headers ✓ Geen locatie ✓ Banner getoond ✓

## 📊 Output Voorbeelden

Bekijk de gegenereerde slides in:
```
output_test/
├── open_dagen_landscape_slide_1.png  (1920×1080)
└── open_dagen_portrait_slide_1.png   (1080×1920)
```

## 🔧 Aanpassingen Maken

### Titel aanpassen
Open `render.py`, zoek naar:
```python
if self.source_type == 'mbo':
    title = "Open dagen mbo Overijssel: ontdek wat bij jou past!"
else:
    title = "Open dagen: ontdek wat bij jou past!"
```

### Andere kleuren
Wijzig in `config.py`:
```python
COLORS = {
    'green': '#C7EF95',   # Jouw nieuwe groen
    'orange': '#FF7D00',  # Jouw nieuwe oranje
}
```

### Layout tweaken
Wijzig in `config.py` → `LAYOUT` sectie:
```python
'date_header_height': 70,  # Maak headers hoger/lager
'institution_block_height': 60,
'block_spacing': 15,       # Meer/minder ruimte tussen
```

## 🆘 Problemen?

### "Module not found" error
```powershell
pip install -r requirements.txt
```

### "Font niet gevonden" warning
- Download Open Sans naar `fonts/` folder
- OF: laat leeg, gebruikt automatisch Arial

### CSV wordt niet goed gelezen
- Check delimiter = puntkomma (;)
- Check kolomnamen: "Datum", "Opleiding", "Locatie", "Wat te doen?"

### Datums komen niet goed
- Formaat moet zijn: "16 januari" of "vrijdag 16 januari 2026"
- Nederlandse maandnamen (januari, februari, maart, etc.)

## 📞 Support

Alle instellingen staan in **config.py** - bekijk deze file eerst!
Voor technische problemen: check console output voor error messages

## 🎉 Klaar!

Je applicatie is volledig functioneel en getest!

**Volgende stappen:**
1. Download Open Sans fonts (optioneel)
2. Bouw EXE met PyInstaller
3. Test EXE op schone Windows machine
4. Distribueer naar eindgebruikers!

---

**Happy narrowcasting! 🎬**
