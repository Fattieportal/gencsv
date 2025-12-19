# Open Dagen Slide Generator

Een standalone Windows desktop applicatie die CSV bestanden met open dagen omzet naar narrowcasting-klare afbeeldingen.

## ✨ Features

- **CSV Import**: Ondersteunt MBO en HBO/Universiteit CSV formaten
- **Automatische Detectie**: Herkent automatisch de bron (MBO vs HBO)
- **Dubbele Oriëntatie**: Genereert landscape (1920×1080) en portrait (1080×1920) slides
- **Slimme Groupering**: Groepeert open dagen per datum met Nederlandse formatting
- **Aanpasbaar**: Configureerbare kleuren, fonts en layout via `config.py`
- **Standalone EXE**: Geen Python installatie nodig voor eindgebruiker

## 📋 Vereisten

- Python 3.8 of hoger
- Windows 10/11

## 🚀 Installatie

### Ontwikkelomgeving

1. **Clone of download het project**

2. **Installeer dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Download Open Sans font** (optioneel maar aanbevolen):
   - Download van [Google Fonts](https://fonts.google.com/specimen/Open+Sans)
   - Maak een `fonts` map in de project root
   - Plaats `OpenSans-Regular.ttf` en `OpenSans-Bold.ttf` in de `fonts` map

4. **Start de applicatie:**
   ```powershell
   python app.py
   ```

## 🔧 Configuratie

Pas instellingen aan in `config.py`:

```python
# Kleuren aanpassen
COLORS = {
    'green': '#C7EF95',
    'orange': '#FF7D00',
}

# Font groottes aanpassen
FONTS = {
    'sizes': {
        'date_header': 40,
        'institution': 28,
    }
}

# Max items per slide
DATA = {
    'max_items_per_slide': 14,
}

# HBO banner aan/uit
HBO_BANNER = {
    'enabled': True,
    'text': '15 januari: deadline aanmelden numerus fixus-opleidingen',
}
```

## 📦 Executable Bouwen

### Stap 1: Installeer PyInstaller
```powershell
pip install pyinstaller
```

### Stap 2: Bouw EXE (met font bundling)

**Optie A: Met Open Sans font (aanbevolen)**
```powershell
pyinstaller --onefile --windowed --name "OpenDagenGenerator" --add-data "fonts;fonts" --icon=icon.ico app.py
```

**Optie B: Zonder custom font (gebruikt systeem fonts)**
```powershell
pyinstaller --onefile --windowed --name "OpenDagenGenerator" app.py
```

### Stap 3: Vind de EXE
De executable staat in: `dist\OpenDagenGenerator.exe`

### Parameters uitleg:
- `--onefile`: Alles in 1 EXE bestand
- `--windowed`: Geen console venster (GUI only)
- `--name`: Naam van de EXE
- `--add-data "fonts;fonts"`: Bundel fonts map
- `--icon`: Optioneel applicatie icoon

## 📁 Project Structuur

```
Calender Generator/
├── app.py              # Tkinter UI (main entry point)
├── parser.py           # CSV parsing & column detection
├── transform.py        # Data cleaning, sorting, grouping
├── render.py           # Image rendering met Pillow
├── config.py           # Alle configuratie settings
├── requirements.txt    # Python dependencies
├── README.md           # Deze file
└── fonts/              # Open Sans fonts (optioneel)
    ├── OpenSans-Regular.ttf
    └── OpenSans-Bold.ttf
```

## 🎨 Gebruik

1. **Start de applicatie** (`app.py` of de EXE)

2. **Selecteer CSV bestand**
   - Klik "Selecteer..." bij CSV Bestand
   - Kies je MBO of HBO CSV file

3. **Kies output map**
   - Klik "Selecteer..." bij Output Map
   - Standaard: Desktop

4. **Configureer opties**
   - ☑ Genereer landscape slides
   - ☑ Genereer portrait slides
   - Max items per slide: 14 (aanpasbaar)

5. **Klik "Genereer Slides"**
   - Status wordt getoond
   - PNG bestanden worden opgeslagen in output map

## 📊 Ondersteunde CSV Formaten

### MBO Format (kiesmbo.nl)
```csv
Datum;Opleiding;Locatie;Wat te doen?
vrijdag 16 januari 2026;Landstede MBO;Rechterland;Open dag
```

### HBO/UNI Format (studiekeuze123.nl)
```csv
Wat te doen?;Opleiding;Datum;Locatie
Discovery Day;Universiteit Utrecht;19 december;Utrecht
```

**Nota**: Applicatie detecteert automatisch het format!

## 🎯 Output

### Bestanden
- `open_dagen_landscape_slide_1.png`
- `open_dagen_landscape_slide_2.png`
- `open_dagen_portrait_slide_1.png`
- `open_dagen_portrait_slide_2.png`

### Layout
- **MBO slides**: Oranje datum headers, zwarte institutie blokken
- **HBO slides**: Groene datum headers, optionele groene banner
- **Format MBO**: `[Instelling] - [Type] - [Locatie]`
- **Format HBO**: `[Instelling] - [Type]`

## 🔍 Troubleshooting

### "Font niet gevonden" warning
- Download Open Sans fonts naar `fonts/` map
- OF: applicatie gebruikt automatisch Arial als fallback

### CSV wordt niet goed gelezen
- Controleer of delimiter een puntkomma (;) is
- Controleer of kolommen "Datum", "Opleiding", "Locatie", "Wat te doen?" heten

### Datum parsing errors
- Controleer of datums in formaat "16 januari" of "vrijdag 16 januari 2026" staan
- Ranges met "t/m" worden automatisch gesplit (alleen startdatum gebruikt)

### EXE is groot (>50MB)
- Normaal! PyInstaller bundelt hele Python runtime
- Gebruik `--onefile` voor 1 bestand i.p.v. map met DLLs

## 🆘 Support

Voor vragen of problemen:
- Check `config.py` voor instellingen
- Controleer CSV format met voorbeelden hierboven
- Bekijk console output voor error messages

## 📝 Licentie

© 2026 - Open Dagen Slide Generator v1.0

---

**Gemaakt met ❤️ voor Nederlandse onderwijsinstellingen**
