# Test Script - Run this to test the application without GUI
# Useful for debugging

import sys
from parser import parse_csv
from transform import transform_data
from render import render_slides

def test_pipeline(csv_path: str, output_folder: str = "output_test", custom_title: str = None):
    """Test the complete pipeline"""
    print("=" * 60)
    print("OPEN DAGEN SLIDE GENERATOR - TEST")
    print("=" * 60)
    
    # Step 1: Parse
    print("\n[1/4] Parsing CSV...")
    try:
        df, source_type = parse_csv(csv_path)
        print(f"   ✓ Parsed {len(df)} rows")
        print(f"   ✓ Detected source: {source_type.upper()}")
        print(f"\n   Columns: {list(df.columns)}")
        print(f"\n   First 3 rows:")
        print(df.head(3))
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Step 2: Transform
    print("\n[2/4] Transforming data...")
    try:
        slides_data = transform_data(df, max_items_per_slide=14)
        print(f"   ✓ Created {len(slides_data)} slides")
        
        for idx, slide in enumerate(slides_data, 1):
            total_items = sum(len(dg['items']) for dg in slide)
            print(f"   - Slide {idx}: {len(slide)} date groups, {total_items} items")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Step 3: Create output folder
    print(f"\n[3/4] Creating output folder...")
    import os
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    print(f"   ✓ Output folder: {output_folder}")
    
    # Step 4: Render
    print("\n[4/4] Rendering slides...")
    try:
        generated_files = render_slides(
            slides_data,
            source_type,
            output_folder,
            generate_landscape=True,
            generate_portrait=True
        )
        print(f"   ✓ Generated {len(generated_files)} files:")
        for f in generated_files:
            print(f"     - {f}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\n" + "=" * 60)
    print("TEST COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test.py <path_to_csv>")
        print("\nExample:")
        print('  python test.py "C:\\Users\\YourName\\Downloads\\open_dagen.csv"')
        sys.exit(1)
    
    csv_path = sys.argv[1]
    test_pipeline(csv_path)
