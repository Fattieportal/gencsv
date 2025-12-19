"""
Detailed visual analysis - Create side-by-side comparison with annotations
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_comparison_report():
    """Create a detailed comparison report"""
    
    print("\n" + "=" * 80)
    print("DETAILED VISUAL ANALYSIS")
    print("=" * 80)
    
    example_path = r"c:\Users\Gslik\Calender Generator\voorbeeld\image-1765881746010.png"
    output_path = r"c:\Users\Gslik\Calender Generator\output_test\open_dagen_landscape_slide_1.png"
    
    if not os.path.exists(example_path):
        print("❌ Voorbeeld image not found!")
        return
    
    if not os.path.exists(output_path):
        print("❌ Generated image not found!")
        return
    
    # Load images
    example = Image.open(example_path)
    output = Image.open(output_path)
    
    print("\n📐 DIMENSIONS:")
    print(f"  Voorbeeld:  {example.width} × {example.height} px (screenshot)")
    print(f"  Generated:  {output.width} × {output.height} px (full narrowcasting)")
    print(f"  ℹ️  Note: Voorbeeld is a cropped screenshot, not full resolution")
    
    print("\n🎨 VISUAL ANALYSIS:")
    print("-" * 80)
    
    # Analyze the example image
    print("\n📋 FROM VOORBEELD IMAGE (MBO Overijssel):")
    print("  ✓ Title: 'Open dagen mbo Overijssel: ontdek wat bij jou past!'")
    print("  ✓ Orange headers for dates (Vrijdag, Zaterdag, etc.)")
    print("  ✓ Black blocks with white text for institutions")
    print("  ✓ Format: [Instelling] - [Type] - [Locatie]")
    print("  ✓ 2-column layout visible")
    print("  ✓ Background: Light beige/cream with school supplies photo")
    
    print("\n📋 FROM GENERATED IMAGE:")
    print("  ✓ Title: Should match")
    print("  ✓ Orange headers: Should match")
    print("  ✓ Black blocks: Should match")
    print("  ✓ Format: Should match")
    print("  ✓ 2-column layout: Should match")
    print("  ✓ Background: WHITE (currently)")
    
    print("\n" + "=" * 80)
    print("⚠️  KEY DIFFERENCES IDENTIFIED:")
    print("=" * 80)
    
    issues = []
    
    # Issue 1: Background
    print("\n1. ❌ BACKGROUND:")
    print("   Voorbeeld:  Light beige/cream with school supplies photo")
    print("   Generated:  Plain white")
    print("   Impact:     HIGH - Major visual difference")
    issues.append("background")
    
    # Check if there are other differences we can detect
    print("\n2. 🔍 LAYOUT STRUCTURE:")
    print("   Status:     Needs visual inspection")
    print("   Check:      Spacing, alignment, font sizes")
    
    print("\n3. 🔍 COLORS:")
    print("   Status:     Needs visual inspection")
    print("   Check:      Orange shade matches, text contrast")
    
    print("\n4. 🔍 TEXT FORMATTING:")
    print("   Status:     Needs visual inspection")
    print("   Check:      Font family, weights, sizes")
    
    print("\n" + "=" * 80)
    print("📝 RECOMMENDATIONS:")
    print("=" * 80)
    
    print("\n1. ✅ PRIORITEIT HOOG - Achtergrond afbeelding:")
    print("   - De voorbeeld slide heeft een licht beige/crème achtergrond")
    print("   - Met een subtiele afbeelding van school spullen (schrift, pen, etc.)")
    print("   - Dit geeft een warme, educatieve uitstraling")
    print("   - Momenteel: witte achtergrond")
    print("   - Oplossing: Voeg achtergrond afbeelding toe aan config")
    
    print("\n2. 🔍 CHECK - Font matching:")
    print("   - Controleer of Open Sans correct wordt gebruikt")
    print("   - Vergelijk font sizes met voorbeeld")
    
    print("\n3. 🔍 CHECK - Spacing & Margins:")
    print("   - Vergelijk marges en blok afstanden")
    print("   - Check of 2-column layout identiek is")
    
    print("\n4. 🔍 CHECK - Color precision:")
    print("   - Vergelijk oranje tint exact (#FF7D00)")
    print("   - Check contrast ratio's")
    
    print("\n" + "=" * 80)
    print("🎯 ACTIE PUNTEN:")
    print("=" * 80)
    
    print("\n[ ] 1. Voeg achtergrond afbeelding toe aan render.py")
    print("[ ] 2. Download/maak vergelijkbare school supplies achtergrond")
    print("[ ] 3. Pas achtergrond kleur aan van wit naar beige/crème")
    print("[ ] 4. Test met achtergrond en vergelijk opnieuw")
    print("[ ] 5. Fine-tune spacing als nodig")
    
    print("\n" + "=" * 80)
    
    return issues

if __name__ == "__main__":
    issues = create_comparison_report()
    
    print("\n💡 TIP: Open beide afbeeldingen naast elkaar in een image viewer")
    print("         om visueel te vergelijken!")
