# FONTS FOLDER

This folder should contain the Open Sans font files for the best visual results.

## Download Open Sans

Visit: https://fonts.google.com/specimen/Open+Sans

Download and place these files here:
- OpenSans-Regular.ttf
- OpenSans-Bold.ttf

## Note

If these font files are missing, the application will automatically fall back to Arial (Windows system font).

The application will work perfectly fine without these custom fonts, but for the exact match to your example slides, Open Sans is recommended.

## For PyInstaller

When building the EXE with PyInstaller, use the `--add-data` flag to bundle this fonts folder:

```
pyinstaller --onefile --windowed --name "OpenDagenGenerator" --add-data "fonts;fonts" app.py
```
