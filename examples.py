"""
Example usage of the Open Dagen Slide Generator modules
Demonstrates how to use the components programmatically
"""

from parser import parse_csv
from transform import transform_data
from render import render_slides
import config

# =============================================================================
# EXAMPLE 1: Basic Usage - Generate slides from CSV
# =============================================================================

def example_basic():
    """Generate slides from a CSV file"""
    
    # Input
    csv_path = r"C:\Users\YourName\Downloads\open_dagen.csv"
    output_folder = r"C:\Users\YourName\Desktop\slides"
    
    # Step 1: Parse CSV
    df, source_type = parse_csv(csv_path)
    print(f"Parsed {len(df)} items from {source_type.upper()} source")
    
    # Step 2: Transform data
    slides_data = transform_data(df, max_items_per_slide=14)
    print(f"Created {len(slides_data)} slides")
    
    # Step 3: Render
    generated_files = render_slides(
        slides_data, 
        source_type, 
        output_folder,
        generate_landscape=True,
        generate_portrait=True
    )
    
    print(f"Generated {len(generated_files)} images")
    for f in generated_files:
        print(f"  - {f}")


# =============================================================================
# EXAMPLE 2: Custom Configuration
# =============================================================================

def example_custom_config():
    """Generate slides with custom settings"""
    
    # Temporarily modify config
    original_max = config.DATA['max_items_per_slide']
    config.DATA['max_items_per_slide'] = 10  # Fewer items per slide
    
    # Disable HBO banner
    config.HBO_BANNER['enabled'] = False
    
    # Generate
    csv_path = "path/to/hbo.csv"
    output_folder = "output_custom"
    
    df, source_type = parse_csv(csv_path)
    slides_data = transform_data(df, max_items_per_slide=10)
    generated_files = render_slides(slides_data, source_type, output_folder)
    
    # Restore config
    config.DATA['max_items_per_slide'] = original_max
    config.HBO_BANNER['enabled'] = True
    
    print(f"Generated with custom settings: {len(generated_files)} files")


# =============================================================================
# EXAMPLE 3: Only Landscape or Only Portrait
# =============================================================================

def example_landscape_only():
    """Generate only landscape slides"""
    
    csv_path = "path/to/mbo.csv"
    output_folder = "output_landscape"
    
    df, source_type = parse_csv(csv_path)
    slides_data = transform_data(df)
    
    generated_files = render_slides(
        slides_data, 
        source_type, 
        output_folder,
        generate_landscape=True,   # ← YES
        generate_portrait=False    # ← NO
    )
    
    print(f"Landscape only: {len(generated_files)} files")


def example_portrait_only():
    """Generate only portrait slides"""
    
    csv_path = "path/to/hbo.csv"
    output_folder = "output_portrait"
    
    df, source_type = parse_csv(csv_path)
    slides_data = transform_data(df)
    
    generated_files = render_slides(
        slides_data, 
        source_type, 
        output_folder,
        generate_landscape=False,  # ← NO
        generate_portrait=True     # ← YES
    )
    
    print(f"Portrait only: {len(generated_files)} files")


# =============================================================================
# EXAMPLE 4: Inspect Data Before Rendering
# =============================================================================

def example_inspect_data():
    """Inspect transformed data structure"""
    
    csv_path = "path/to/csv"
    df, source_type = parse_csv(csv_path)
    slides_data = transform_data(df)
    
    # Inspect structure
    for slide_idx, slide in enumerate(slides_data, 1):
        print(f"\nSlide {slide_idx}:")
        
        for date_group in slide:
            print(f"  Date: {date_group['date']}")
            print(f"  Items: {len(date_group['items'])}")
            
            for item in date_group['items']:
                print(f"    - {item['institution']}")
                print(f"      Type: {item['event_type']}")
                print(f"      Location: {item['location']}")


# =============================================================================
# EXAMPLE 5: Error Handling
# =============================================================================

def example_with_error_handling():
    """Robust example with error handling"""
    
    import os
    
    csv_path = "path/to/csv"
    output_folder = "output"
    
    try:
        # Validate CSV exists
        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"CSV not found: {csv_path}")
        
        # Parse
        df, source_type = parse_csv(csv_path)
        
        if len(df) == 0:
            raise ValueError("CSV is empty or has no valid data")
        
        # Transform
        slides_data = transform_data(df)
        
        if len(slides_data) == 0:
            raise ValueError("No slides could be created from the data")
        
        # Create output folder
        os.makedirs(output_folder, exist_ok=True)
        
        # Render
        generated_files = render_slides(slides_data, source_type, output_folder)
        
        print(f"✓ Success! Generated {len(generated_files)} files")
        return True
        
    except FileNotFoundError as e:
        print(f"✗ File error: {e}")
        return False
    except ValueError as e:
        print(f"✗ Data error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return False


# =============================================================================
# EXAMPLE 6: Batch Processing Multiple CSVs
# =============================================================================

def example_batch_process():
    """Process multiple CSV files at once"""
    
    import os
    
    csv_files = [
        "path/to/mbo_january.csv",
        "path/to/mbo_february.csv",
        "path/to/hbo_january.csv",
    ]
    
    output_base = "output_batch"
    
    for csv_file in csv_files:
        if not os.path.exists(csv_file):
            print(f"Skipping missing file: {csv_file}")
            continue
        
        # Create subfolder for each CSV
        csv_name = os.path.splitext(os.path.basename(csv_file))[0]
        output_folder = os.path.join(output_base, csv_name)
        os.makedirs(output_folder, exist_ok=True)
        
        try:
            print(f"\nProcessing: {csv_name}...")
            df, source_type = parse_csv(csv_file)
            slides_data = transform_data(df)
            generated_files = render_slides(slides_data, source_type, output_folder)
            print(f"  ✓ Generated {len(generated_files)} files")
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    print("\nBatch processing complete!")


# =============================================================================
# EXAMPLE 7: Custom Colors Per Slide
# =============================================================================

def example_custom_colors():
    """Generate slides with custom colors"""
    
    # Save original colors
    original_green = config.COLORS['green']
    original_orange = config.COLORS['orange']
    
    # Set custom colors
    config.COLORS['green'] = '#90EE90'   # Light green
    config.COLORS['orange'] = '#FFA500'  # Different orange
    
    # Generate
    csv_path = "path/to/csv"
    output_folder = "output_custom_colors"
    
    df, source_type = parse_csv(csv_path)
    slides_data = transform_data(df)
    generated_files = render_slides(slides_data, source_type, output_folder)
    
    # Restore original colors
    config.COLORS['green'] = original_green
    config.COLORS['orange'] = original_orange
    
    print(f"Generated with custom colors: {len(generated_files)} files")


# =============================================================================
# Run an example
# =============================================================================

if __name__ == "__main__":
    print("Open Dagen Slide Generator - Example Usage")
    print("=" * 60)
    
    # Uncomment to run an example:
    # example_basic()
    # example_custom_config()
    # example_landscape_only()
    # example_inspect_data()
    # example_with_error_handling()
    # example_batch_process()
    # example_custom_colors()
    
    print("\nEdit this file to uncomment and run examples!")
