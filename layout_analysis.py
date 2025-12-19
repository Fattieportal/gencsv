"""
Analyze layout issues - items falling out of view
"""

from PIL import Image, ImageDraw, ImageFont
import config

def analyze_layout_capacity():
    """Calculate how many items can fit on a slide"""
    
    print("=" * 80)
    print("LAYOUT CAPACITY ANALYSIS")
    print("=" * 80)
    
    # Landscape dimensions
    width = config.DIMENSIONS['landscape']['width']
    height = config.DIMENSIONS['landscape']['height']
    layout = config.LAYOUT['landscape']
    
    print(f"\n📐 CANVAS SIZE: {width} × {height} px")
    
    # Calculate available vertical space
    content_start = layout['content_start_y']
    available_height = height - content_start
    
    print(f"\n📊 VERTICAL SPACE:")
    print(f"  Title area:          0 → {layout['title_y']} px")
    print(f"  Banner area:         {layout['banner_y']} → {layout['content_start_y']} px")
    print(f"  Content area:        {content_start} → {height} px")
    print(f"  Available height:    {available_height} px")
    
    # Calculate how many items fit in single column
    date_height = layout['date_header_height']
    item_height = layout['institution_block_height']
    spacing = layout['block_spacing']
    
    print(f"\n📏 BLOCK DIMENSIONS:")
    print(f"  Date header height:  {date_height} px")
    print(f"  Institution height:  {item_height} px")
    print(f"  Block spacing:       {spacing} px")
    
    # Calculate capacity for 1 date group with N items
    print(f"\n🔢 CAPACITY CALCULATION:")
    print(f"  One date header + 1 item = {date_height + spacing + item_height + spacing} px")
    
    # Example: 1 date with 2 items
    one_date_two_items = date_height + spacing + (item_height + spacing) * 2
    print(f"  One date + 2 items = {one_date_two_items} px")
    
    # In 2 columns, we have roughly half the height per column
    col_height = available_height
    print(f"\n📋 SINGLE COLUMN CAPACITY:")
    print(f"  Available: {col_height} px")
    
    # Estimate max items
    # Assuming average: 7 date groups with 2 items each = 14 items
    estimated_height = 7 * (date_height + spacing + item_height * 2 + spacing * 2)
    print(f"  Estimated for 7 dates + 14 items: {estimated_height} px")
    
    if estimated_height > col_height:
        print(f"  ⚠️  OVERFLOW! {estimated_height - col_height} px over capacity")
    else:
        print(f"  ✓ Fits with {col_height - estimated_height} px to spare")
    
    print("\n" + "=" * 80)
    print("🔍 ISSUES IDENTIFIED:")
    print("=" * 80)
    
    print("\n1. ❌ CONTENT OVERFLOW:")
    print("   Problem: Items can fall out of visible area")
    print("   Cause:   content_start_y = 220, leaving only ~860px for content")
    print("   Solution: Reduce header areas OR implement scrolling/pagination")
    
    print("\n2. ❌ NO OVERFLOW PROTECTION:")
    print("   Problem: No check if content fits within bounds")
    print("   Solution: Add bounds checking in render.py")
    
    print("\n3. 🔍 VOORBEELD ANALYSIS:")
    print("   The example image shows ~12 items perfectly fitting")
    print("   This suggests tighter spacing or smaller blocks")
    
    print("\n" + "=" * 80)
    print("💡 RECOMMENDED FIXES:")
    print("=" * 80)
    
    print("\n✅ Option 1: Reduce spacing (QUICK FIX)")
    print("   - Reduce block_spacing from 15 to 10")
    print("   - Reduce title_y from 60 to 40")
    print("   - Reduce content_start_y from 220 to 180")
    
    print("\n✅ Option 2: Smaller blocks")
    print("   - Reduce date_header_height from 70 to 60")
    print("   - Reduce institution_block_height from 60 to 50")
    
    print("\n✅ Option 3: Dynamic sizing (BEST)")
    print("   - Calculate block sizes based on number of items")
    print("   - Ensure everything fits within bounds")
    print("   - Scale down if needed")
    
    print("\n✅ Option 4: Better pagination")
    print("   - Don't exceed viewport height")
    print("   - Split to next slide earlier (e.g., max 10 items)")
    
    # Analyze HBO example
    print("\n" + "=" * 80)
    print("📊 HBO EXAMPLE ANALYSIS:")
    print("=" * 80)
    print("\nFrom the screenshot, I count:")
    print("  Left column:  ~6-7 date groups")
    print("  Right column: ~5-6 date groups")
    print("  Total items:  ~12 items")
    print("  All visible:  YES ✓")
    print("\nKey observation: Tighter spacing than our default config")

if __name__ == "__main__":
    analyze_layout_capacity()
