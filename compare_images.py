"""
Image comparison script - Compare example slides with generated output
"""

from PIL import Image
import os

def analyze_image(img_path):
    """Analyze image properties"""
    img = Image.open(img_path)
    return {
        'path': img_path,
        'size': img.size,
        'mode': img.mode,
        'format': img.format,
    }

def compare_images():
    """Compare example and output images"""
    
    print("=" * 80)
    print("IMAGE COMPARISON: Voorbeeld vs Generated Output")
    print("=" * 80)
    
    # Example images
    example_landscape = r"c:\Users\Gslik\Calender Generator\voorbeeld\image-1765881746010.png"
    example_portrait = r"c:\Users\Gslik\Calender Generator\voorbeeld\image-1765881766140.png"
    
    # Generated images
    output_landscape = r"c:\Users\Gslik\Calender Generator\output_test\open_dagen_landscape_slide_1.png"
    output_portrait = r"c:\Users\Gslik\Calender Generator\output_test\open_dagen_portrait_slide_1.png"
    
    # Analyze all images
    print("\n📊 IMAGE PROPERTIES:")
    print("-" * 80)
    
    if os.path.exists(example_landscape):
        info = analyze_image(example_landscape)
        print(f"\n✓ VOORBEELD Landscape:")
        print(f"  Size: {info['size'][0]} × {info['size'][1]} pixels")
        print(f"  Mode: {info['mode']}")
        
        # Open and display some info
        img = Image.open(example_landscape)
        print(f"  Actual dimensions: {img.width} × {img.height}")
    
    if os.path.exists(output_landscape):
        info = analyze_image(output_landscape)
        print(f"\n✓ GENERATED Landscape:")
        print(f"  Size: {info['size'][0]} × {info['size'][1]} pixels")
        print(f"  Mode: {info['mode']}")
    
    if os.path.exists(example_portrait):
        info = analyze_image(example_portrait)
        print(f"\n✓ VOORBEELD Portrait:")
        print(f"  Size: {info['size'][0]} × {info['size'][1]} pixels")
        print(f"  Mode: {info['mode']}")
    
    if os.path.exists(output_portrait):
        info = analyze_image(output_portrait)
        print(f"\n✓ GENERATED Portrait:")
        print(f"  Size: {info['size'][0]} × {info['size'][1]} pixels")
        print(f"  Mode: {info['mode']}")
    
    print("\n" + "=" * 80)
    print("Opening images for visual comparison...")
    print("=" * 80)
    
    # Open images for visual inspection
    if os.path.exists(example_landscape):
        Image.open(example_landscape).show(title="VOORBEELD Landscape")
    
    if os.path.exists(output_landscape):
        Image.open(output_landscape).show(title="GENERATED Landscape")
    
    print("\nImages opened in default viewer for comparison.")
    print("\nPlease visually compare:")
    print("  - Layout and spacing")
    print("  - Font sizes and positioning")
    print("  - Colors (orange/green)")
    print("  - Text alignment")
    print("  - Overall visual match")

if __name__ == "__main__":
    compare_images()
