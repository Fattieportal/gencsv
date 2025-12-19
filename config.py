"""
Configuration file for Open Days Slide Generator
All styling, colors, fonts, and layout settings
"""

# ============================================================================
# COLORS
# ============================================================================
COLORS = {
    'green': '#C7EF95',
    'orange': '#FF7D00',
    'black': '#000000',
    'white': '#FFFFFF',
    'background': '#FAFAFA',  # Very light gray/off-white for background
}

# ============================================================================
# BACKGROUND IMAGE
# ============================================================================
BACKGROUND = {
    'enabled': True,
    'image_path': 'estee-janssens-zni0zgb3bkQ-unsplash.jpg',
    'opacity': 0.3,  # 30% opacity for subtle background
}

# ============================================================================
# FONTS
# ============================================================================
FONTS = {
    'family': 'Open Sans',
    'fallback': 'Arial',  # Fallback if Open Sans is not available
    'weights': {
        'title': 'bold',       # Title should be bold
        'date_header': 'bold', # Date headers should be bold
        'banner': 'regular',   # Banner regular
        'institution': 'bold',  # Institution blocks BOLD for readability
    }
    # Font sizes are now defined per-orientation in LAYOUT section
}

# Font file path (relative to project root)
# Will be bundled with PyInstaller
FONT_FILE = 'fonts/OpenSans-Regular.ttf'
FONT_BOLD_FILE = 'fonts/OpenSans-Bold.ttf'
FONT_SEMIBOLD_FILE = 'fonts/OpenSans-SemiBold.ttf'

# ============================================================================
# IMAGE DIMENSIONS
# ============================================================================
DIMENSIONS = {
    'landscape': {
        'width': 1920,
        'height': 1080,
    },
    'portrait': {
        'width': 1080,
        'height': 1920,
    }
}

# ============================================================================
# LAYOUT SETTINGS (SAFE AREA + CONTENT RECT)
# ============================================================================
LAYOUT = {
    'landscape': {
        # === SAFE AREA MARGINS - MEER WITRUIMTE, SMALLERE TEKSTBALKEN ===
        'margin_x_percent': 0.26,     # 22% horizontal margins = 44% witruimte totaal (agenda = 56% breed)
        'margin_top_percent': 0.13,   # 13% top margin (~140px bij 1080px)
        'margin_bottom_percent': 0.13, # 13% bottom margin (~140px)
        
        # === TITLE & BANNER ===
        'title_y': 50,                # Y position for main title
        'banner_y': 95,               # Y position for special banner (HBO)
        'banner_height': 45,          # Height of banner box
        
        # === DATE & EVENT BARS - MAXIMAAL COMPACT voor 14+ items ===
        'date_header_height': 44,     # Compacter om ruimte te maken (was 45)
        'institution_block_height': 64,  # Hoger voor goede multi-line (was 60)
        'block_spacing': 9,           # Minimale spacing (was 10)
        'date_group_spacing': 18,     # Minimale spacing tussen groups (was 20)
        
        # === COLUMN LAYOUT ===
        'column_gap_percent': 0.04,   # 4% gap between two columns
        'column_inset_percent': 0.015, # 1.5% inset binnen elke kolom
        
        # === TEXT SETTINGS - BOLD ===
        'text_padding': 18,           # Horizontal padding inside bars
        'font_size_title': 40,        # Title font size (corps 40)
        'font_size_date': 30,         # Date header font size (corps 30)
        'font_size_event': 20,        # Event text font size (corps 20)
    },
    'portrait': {
        # === SAFE AREA MARGINS - AANGEPAST voor 14 items ===
        'margin_x_percent': 0.26,     # 26% horizontal margins voor goede witruimte
        'margin_top_percent': 0.10,   # 10% top margin (was 12%, titel dichter bij agenda)
        'margin_bottom_percent': 0.08, # 8% bottom margin (was 13%, meer verticale ruimte)
        
        # === TITLE & BANNER ===
        'title_y': 96,                # Y position for main title (precies tussen top en content)
        'banner_y': 145,              # Y position for special banner
        'banner_height': 58,          # Height of banner box
        
        # === DATE & EVENT BARS - MAXIMAAL COMPACT voor 14 items ===
        'date_header_height': 44,     # Zeer compact (was 48)
        'institution_block_height': 58,  # Zeer compact (was 62)
        'block_spacing': 8,           # Minimale spacing (was 10)
        'date_group_spacing': 16,     # Minimale spacing tussen groups (was 20)
        
        # === COLUMN LAYOUT ===
        'column_inset_percent': 0.015, # 1.5% inset from content_rect edges
        
        # === TEXT SETTINGS - BOLD ===
        'text_padding': 17,           # Horizontal padding inside bars
        'font_size_title': 40,        # Title font size (corps 40)
        'font_size_date': 30,         # Date header font size (corps 30)
        'font_size_event': 20,        # Event text font size (corps 20)
    }
}

# ============================================================================
# HBO SPECIAL BANNER
# ============================================================================
HBO_BANNER = {
    'enabled': False,  # Disabled - banner text is specific to each CSV
    'text': '15 januari: deadline aanmelden numerus fixus-opleidingen',
}

# ============================================================================
# DATA PROCESSING
# ============================================================================
DATA = {
    'max_items_per_slide': 14,  # Target: 12-14 items per slide (landscape)
    'max_items_portrait': 14,   # 14 items voor portrait (was 12)
    'date_format': {
        'locale': 'nl_NL',  # Dutch locale
        'output': '%A %d %B',  # Format: "Vrijdag 19 december"
    }
}

# ============================================================================
# TEXT SETTINGS
# ============================================================================
TEXT = {
    'max_lines': 2,              # Maximum lines for institution text
    'truncate_with_ellipsis': True,  # Add ... if text is too long
    'line_height_multiplier': 1.30,   # Line spacing multiplier (1.85 = 85% extra ruimte tussen regels)
    'wrap_strategy': 'balanced',      # 'balanced' = try to balance line lengths, 'greedy' = fill first line
}

# ============================================================================
# CSV COLUMN MAPPINGS
# ============================================================================
CSV_MAPPINGS = {
    'mbo': {
        'date': 'Datum',
        'institution': 'Opleiding',
        'location': 'Locatie',
        'event_type': 'Wat te doen?',
        'format': '{institution}: {event_type}, {location}',  # MBO shows location
    },
    'hbo': {
        'date': 'Datum',
        'institution': 'Opleiding',
        'location': 'Locatie',
        'event_type': 'Wat te doen?',
        'format': '{institution}: {event_type}',  # HBO doesn't show location
    }
}

# ============================================================================
# OUTPUT SETTINGS
# ============================================================================
OUTPUT = {
    'format': 'PNG',
    'quality': 95,
    'filename_template': 'open_dagen_{orientation}_slide_{number}.png',
}

# ============================================================================
# UI DEFAULTS
# ============================================================================
UI_DEFAULTS = {
    'generate_landscape': True,
    'generate_portrait': True,
    'max_items_per_slide': 12,
}
