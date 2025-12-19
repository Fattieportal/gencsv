"""
Image Rendering Module
Generates narrowcasting slides using Pillow
"""

from PIL import Image, ImageDraw, ImageFont
import os
import sys
import json
from typing import List, Dict, Tuple
import config


def get_base_path():
    """Get the base path for the application (handles PyInstaller bundling)"""
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        return os.path.dirname(sys.executable)
    else:
        # Running as script
        return os.path.dirname(os.path.abspath(__file__))


def load_user_config():
    """Load user configuration from user_config.json if it exists"""
    base_path = get_base_path()
    user_config_path = os.path.join(base_path, 'user_config.json')
    
    if os.path.exists(user_config_path):
        try:
            with open(user_config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Warning: Could not load user_config.json: {e}")
            pass
    return None


class SlideRenderer:
    """Render open days data as images"""
    
    def __init__(self, orientation: str = 'landscape', source_type: str = 'mbo', 
                 show_banner: bool = False):
        self.orientation = orientation
        self.source_type = source_type
        self.show_banner = show_banner
        
        # Load user config if available
        self.user_config = load_user_config()
        
        # Get dimensions and layout
        self.width = config.DIMENSIONS[orientation]['width']
        self.height = config.DIMENSIONS[orientation]['height']
        self.layout = config.LAYOUT[orientation]
        
        # Load fonts
        self.fonts = self._load_fonts()
    
    def _get_color(self, color_key: str, default: str = None) -> str:
        """Get color from user_config or fallback to config.py"""
        if self.user_config and 'colors' in self.user_config:
            return self.user_config['colors'].get(color_key, default or config.COLORS.get(color_key.replace('_color', ''), '#000000'))
        return default or config.COLORS.get(color_key.replace('_color', ''), '#000000')
    
    def _get_title(self) -> str:
        """Get title from user_config or fallback to default"""
        if self.user_config and 'titles' in self.user_config:
            return self.user_config['titles'].get(self.source_type, 
                f"Open dagen {self.source_type}: ontdek wat bij jou past!")
        
        # Fallback
        if self.source_type == 'mbo':
            return "Open dagen mbo: ontdek wat bij jou past!"
        else:
            return "Open dagen: ontdek wat bij jou past!"
    
    def _load_fonts(self) -> Dict:
        """Load fonts with fallback"""
        fonts = {}
        
        # Get font sizes from layout config
        layout_config = config.LAYOUT[self.orientation]
        font_size_title = layout_config.get('font_size_title', 40)
        font_size_date = layout_config.get('font_size_date', 30)
        font_size_event = layout_config.get('font_size_event', 22)
        font_size_banner = 26  # Banner size
        
        # Try to load Bold variant for all fonts
        font_bold_loaded = False
        
        if os.path.exists(config.FONT_BOLD_FILE):
            try:
                fonts['banner'] = ImageFont.truetype(config.FONT_BOLD_FILE, font_size_banner)
                fonts['title'] = ImageFont.truetype(config.FONT_BOLD_FILE, font_size_title)
                fonts['date_header'] = ImageFont.truetype(config.FONT_BOLD_FILE, font_size_date)
                fonts['institution'] = ImageFont.truetype(config.FONT_BOLD_FILE, font_size_event)
                font_bold_loaded = True
            except:
                pass
        
        # Fallback to system fonts
        if not font_bold_loaded:
            try:
                # Try Arial Bold as fallback for all
                fonts['banner'] = ImageFont.truetype('arialbd.ttf', font_size_banner)
                fonts['title'] = ImageFont.truetype('arialbd.ttf', font_size_title)
                fonts['date_header'] = ImageFont.truetype('arialbd.ttf', font_size_date)
                fonts['institution'] = ImageFont.truetype('arialbd.ttf', font_size_event)
            except:
                # Use default PIL font as last resort
                default_font = ImageFont.load_default()
                fonts['title'] = default_font
                fonts['banner'] = default_font
                fonts['date_header'] = default_font
                fonts['institution'] = default_font
        
        return fonts
    
    def _calculate_content_rect(self) -> Tuple[int, int, int, int]:
        """
        Calculate the content rectangle (safe area) based on percentage margins
        Returns: (x_left, y_top, x_right, y_bottom)
        """
        margin_x_percent = self.layout.get('margin_x_percent', 0.08)
        margin_top_percent = self.layout.get('margin_top_percent', 0.14)
        margin_bottom_percent = self.layout.get('margin_bottom_percent', 0.08)
        
        margin_x = int(self.width * margin_x_percent)
        margin_top = int(self.height * margin_top_percent)
        margin_bottom = int(self.height * margin_bottom_percent)
        
        x_left = margin_x
        y_top = margin_top
        x_right = self.width - margin_x
        y_bottom = self.height - margin_bottom
        
        return (x_left, y_top, x_right, y_bottom)
    
    def _draw_text_centered(self, draw: ImageDraw, text: str, y: int, 
                           font: ImageFont, color: str, max_width: int = None):
        """Draw centered text with precise centering"""
        if max_width is None:
            # Calculate max width from content_rect
            content_rect = self._calculate_content_rect()
            max_width = content_rect[2] - content_rect[0]  # x_right - x_left
        
        # Get text bounding box for precise measurements
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Center horizontally (exact center of canvas)
        x = (self.width - text_width) // 2
        
        # Adjust y for baseline alignment
        y_adjusted = y - bbox[1]
        
        draw.text((x, y_adjusted), text, font=font, fill=color)
    
    def _calculate_block_height(self, text: str, base_height: int, font: ImageFont, 
                               max_width: int, draw: ImageDraw) -> int:
        """Calculate optimal block height based on number of text lines"""
        padding = self.layout.get('text_padding', 25)
        max_text_width = max_width - 2 * padding
        
        # Check how many lines this text will need
        lines = self._wrap_text(text, font, max_text_width, draw)
        
        if len(lines) == 1:
            return base_height
        else:
            # Voor 2 regels: voeg extra hoogte toe (bijv. 20-25px) om dezelfde margins te behouden
            return base_height + 22
    
    def _draw_box_with_text(self, draw: ImageDraw, text: str, x: int, y: int, 
                           width: int, height: int, bg_color: str, text_color: str, 
                           font: ImageFont):
        """Draw a colored box with text, properly centered vertically (supports multi-line)"""
        # Draw rectangle
        draw.rectangle([x, y, x + width, y + height], fill=bg_color)
        
        # Draw text (left-aligned with padding, vertically centered)
        padding = self.layout.get('text_padding', 25)  # Gebruik configurable padding
        max_text_width = width - 2 * padding
        
        # Allow multi-line for both landscape and portrait
        lines = self._wrap_text(text, font, max_text_width, draw)
        
        # Get actual text height for first line
        bbox = draw.textbbox((0, 0), lines[0], font=font)
        single_line_height = bbox[3] - bbox[1]
        
        # Voor consistent appearance: gebruik DEZELFDE top/bottom margins voor 1 en 2 regels
        # Strategie: gebruik minimale line spacing tussen regels (4px), en centreer het blok
        if len(lines) == 1:
            # Single line: center it vertically
            total_text_height = single_line_height
            top_margin = (height - total_text_height) // 2
            line_spacing = 0
        else:
            # Multi-line: use minimal spacing between lines
            line_spacing = 4  # Zeer kleine spacing tussen regels
            total_text_height = len(lines) * single_line_height + (len(lines) - 1) * line_spacing
            top_margin = (height - total_text_height) // 2
        
        # Draw each line with consistent positioning
        for i, line in enumerate(lines):
            if i == 0:
                # First line - calculate Y position from top_margin
                bbox = draw.textbbox((0, 0), line, font=font)
                # Compensate for bbox offset to get precise positioning
                current_y = y + top_margin - bbox[1]
            else:
                # Subsequent lines - add single_line_height + line_spacing
                current_y = y + top_margin - bbox[1] + i * (single_line_height + line_spacing)
            
            draw.text((x + padding, current_y), line, font=font, fill=text_color)
    
    def _wrap_text(self, text: str, font: ImageFont, max_width: int, 
                   draw: ImageDraw) -> list:
        """Wrap text into multiple lines (max 2 lines) with smart line breaking"""
        max_lines = config.TEXT.get('max_lines', 2)
        wrap_strategy = config.TEXT.get('wrap_strategy', 'balanced')
        
        # Check if text fits in one line
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        
        if text_width <= max_width:
            return [text]
        
        # Text needs to wrap
        words = text.split()
        
        if wrap_strategy == 'balanced' and max_lines == 2:
            # Try to balance the lines by splitting roughly in the middle
            return self._balanced_wrap(text, words, font, max_width, draw)
        else:
            # Greedy wrapping - fill first line as much as possible
            return self._greedy_wrap(words, font, max_width, draw, max_lines)
    
    def _balanced_wrap(self, text: str, words: list, font: ImageFont, 
                       max_width: int, draw: ImageDraw) -> list:
        """Balance text across 2 lines for better appearance, prefer natural break points"""
        if len(words) <= 1:
            return [self._truncate_text(text, font, max_width, draw)]
        
        # PREFERRED: Try splitting at colon or comma (natural break points)
        # This handles cases like "Institution: Event, Location"
        for separator in [':', ',']:
            if separator in text:
                parts = text.split(separator, 1)
                if len(parts) == 2:
                    # Try keeping separator with first part
                    line1 = parts[0] + separator
                    line2 = parts[1].strip()
                    
                    bbox1 = draw.textbbox((0, 0), line1, font=font)
                    bbox2 = draw.textbbox((0, 0), line2, font=font)
                    width1 = bbox1[2] - bbox1[0]
                    width2 = bbox2[2] - bbox2[0]
                    
                    # If both lines fit, use this split!
                    if width1 <= max_width and width2 <= max_width:
                        return [line1, line2]
        
        # Phrases that should not be split (keep together)
        keep_together_phrases = [
            'open dag', 'open dagen', 'meelopen dag', 'meelopen dagen',
            'voorlichtings avond', 'voorlichtingsavond', 'info avond',
            'studie keuze', 'studiekeuze', 'kennis maken', 'kennismaken'
        ]
        
        # Try splitting at different points to find the most balanced
        best_split = None
        best_score = float('inf')
        
        for split_point in range(1, len(words)):
            # Check if split would break a common phrase
            if split_point < len(words):
                # Check phrase before split
                if split_point >= 2:
                    phrase_before = ' '.join(words[split_point-2:split_point]).lower()
                    if any(phrase in phrase_before for phrase in keep_together_phrases):
                        continue  # Skip this split point
                
                # Check phrase after split
                if split_point < len(words) - 1:
                    phrase_after = ' '.join(words[split_point:split_point+2]).lower()
                    if any(phrase in phrase_after for phrase in keep_together_phrases):
                        continue  # Skip this split point
            
            line1 = ' '.join(words[:split_point])
            line2 = ' '.join(words[split_point:])
            
            bbox1 = draw.textbbox((0, 0), line1, font=font)
            bbox2 = draw.textbbox((0, 0), line2, font=font)
            width1 = bbox1[2] - bbox1[0]
            width2 = bbox2[2] - bbox2[0]
            
            # Both lines must fit
            if width1 <= max_width and width2 <= max_width:
                # Score based on line length difference (prefer balanced)
                score = abs(width1 - width2)
                if score < best_score:
                    best_score = score
                    best_split = split_point
        
        if best_split:
            line1 = ' '.join(words[:best_split])
            line2 = ' '.join(words[best_split:])
            return [line1, line2]
        
        # If no balanced split works, use greedy
        return self._greedy_wrap(words, font, max_width, draw, 2)
    
    def _greedy_wrap(self, words: list, font: ImageFont, max_width: int, 
                     draw: ImageDraw, max_lines: int) -> list:
        """Fill each line as much as possible"""
        lines = []
        current_line = []
        
        for i, word in enumerate(words):
            test_line = ' '.join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            test_width = bbox[2] - bbox[0]
            
            if test_width <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    # Single word too long, truncate it
                    truncated = self._truncate_text(word, font, max_width, draw)
                    lines.append(truncated)
                    return lines
                
                # If we already have max_lines - 1 lines, truncate the rest
                if len(lines) >= max_lines - 1:
                    remaining_words = words[i:]
                    remaining_text = ' '.join(remaining_words)
                    truncated = self._truncate_text(remaining_text, font, max_width, draw)
                    lines.append(truncated)
                    return lines[:max_lines]
        
        # Add last line
        if current_line:
            final_line = ' '.join(current_line)
            # Check if it fits, otherwise truncate
            bbox = draw.textbbox((0, 0), final_line, font=font)
            if bbox[2] - bbox[0] > max_width:
                final_line = self._truncate_text(final_line, font, max_width, draw)
            lines.append(final_line)
        
        return lines[:max_lines]
    
    def _truncate_text(self, text: str, font: ImageFont, max_width: int, 
                       draw: ImageDraw) -> str:
        """Truncate text to fit within max_width"""
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        
        if text_width <= max_width:
            return text
        
        # Truncate with ellipsis
        while text_width > max_width and len(text) > 0:
            text = text[:-1]
            test_text = text + '...'
            bbox = draw.textbbox((0, 0), test_text, font=font)
            text_width = bbox[2] - bbox[0]
        
        return text + '...'
    
    def render_slide(self, slide_data: List[Dict], slide_number: int, 
                    title: str = None) -> Tuple[Image.Image, List[Dict]]:
        """
        Render a single slide
        slide_data: List of date groups for this slide
        Returns: (Image, List of overflow date_groups that didn't fit)
        """
        # Get background settings from user_config or config
        bg_enabled = config.BACKGROUND.get('enabled', False)
        bg_path = config.BACKGROUND.get('image_path', '')
        bg_opacity = config.BACKGROUND.get('opacity', 0.3)
        bg_color = self._get_color('background_color', config.COLORS.get('background', '#FAFAFA'))
        
        if self.user_config and 'background_image' in self.user_config:
            bg_enabled = self.user_config['background_image'].get('enabled', bg_enabled)
            bg_path = self.user_config['background_image'].get('path', bg_path)
            bg_opacity = self.user_config['background_image'].get('opacity', bg_opacity)
        
        # Resolve background image path (relative to exe location when frozen)
        if bg_path and not os.path.isabs(bg_path):
            base_path = get_base_path()
            bg_path = os.path.join(base_path, bg_path)
        
        # Create blank image with optional background image
        if bg_enabled:
            if os.path.exists(bg_path):
                try:
                    # Load and resize background image
                    bg_img = Image.open(bg_path)
                    bg_img = bg_img.resize((self.width, self.height), Image.Resampling.LANCZOS)
                    
                    # Create base color layer
                    base = Image.new('RGB', (self.width, self.height), bg_color)
                    
                    # Blend background image with base
                    img = Image.blend(base, bg_img, bg_opacity)
                except:
                    # Fallback to solid color if image loading fails
                    img = Image.new('RGB', (self.width, self.height), bg_color)
            else:
                img = Image.new('RGB', (self.width, self.height), bg_color)
        else:
            img = Image.new('RGB', (self.width, self.height), bg_color)
        
        draw = ImageDraw.Draw(img)
        
        current_y = self.layout['title_y']
        
        # Draw title (BOLD and CENTERED) - from user_config or default
        if title is None:
            title = self._get_title()
        
        self._draw_text_centered(draw, title, current_y, self.fonts['title'], 
                                config.COLORS['black'])
        
        current_y = self.layout['banner_y']
        
        # Draw special banner for HBO
        if self.show_banner and self.source_type == 'hbo' and config.HBO_BANNER['enabled']:
            content_rect = self._calculate_content_rect()
            banner_x = content_rect[0]  # x_left
            banner_width = content_rect[2] - content_rect[0]  # x_right - x_left
            self._draw_box_with_text(
                draw, 
                config.HBO_BANNER['text'],
                banner_x,
                current_y,
                banner_width,
                self.layout['banner_height'],
                config.COLORS['green'],
                config.COLORS['black'],
                self.fonts['banner']
            )
        
        # Start content area - use content_rect
        content_rect = self._calculate_content_rect()
        content_start_y = content_rect[1]  # y_top of content_rect
        
        # Calculate if we need 2 columns (landscape only)
        use_columns = self.orientation == 'landscape' and self._should_use_columns(slide_data)
        
        # Render and collect overflow items
        if use_columns:
            overflow = self._render_two_columns(draw, slide_data, content_rect)
        else:
            overflow = self._render_single_column(draw, slide_data, content_rect)
        
        return img, overflow
    
    def _should_use_columns(self, slide_data: List[Dict]) -> bool:
        """Determine if slide should use 2-column layout"""
        total_items = sum(len(date_group['items']) for date_group in slide_data)
        # Use 2 columns if more than 7 items
        return total_items > 7
    
    def _render_single_column(self, draw: ImageDraw, slide_data: List[Dict], content_rect: Tuple[int, int, int, int]) -> List[Dict]:
        """Render content in single column using content_rect
        Returns: List of date_groups that didn't fit (overflow)
        """
        x_left, y_top, x_right, y_bottom = content_rect
        
        # Apply inset within content_rect
        inset_percent = self.layout.get('column_inset_percent', 0.03)
        inset = int((x_right - x_left) * inset_percent)
        
        column_x = x_left + inset
        column_width = (x_right - x_left) - 2 * inset
        current_y = y_top
        
        date_group_spacing = self.layout.get('date_group_spacing', 20)
        
        # FIRST PASS: Check if all items fit with current settings
        total_items = sum(len(dg['items']) for dg in slide_data)
        available_height = y_bottom - y_top
        
        # Calculate required space with current settings
        required_space = 0
        for i, dg in enumerate(slide_data):
            required_space += self.layout['date_header_height'] + self.layout['block_spacing']
            required_space += len(dg['items']) * (self.layout['institution_block_height'] + self.layout['block_spacing'])
            if i < len(slide_data) - 1:
                required_space += date_group_spacing
        
        # If items don't fit, apply dynamic compacting
        compact_factor = 1.0
        if required_space > available_height:
            compact_factor = available_height / required_space
            print(f"⚠ Warning: {total_items} items don't fit in available space. Applying {compact_factor:.2%} compacting.")
        
        # Apply compacting to spacing (not to bar heights for readability)
        block_spacing = max(2, int(self.layout['block_spacing'] * compact_factor))
        date_group_spacing_compact = max(5, int(date_group_spacing * compact_factor))
        
        overflow_items = []  # Track date_groups that don't fit
        
        for i, date_group in enumerate(slide_data):
            # Calculate space needed for this entire date group
            space_needed = self.layout['date_header_height']
            space_needed += block_spacing
            space_needed += len(date_group['items']) * (self.layout['institution_block_height'] + block_spacing)
            
            # Add date group spacing if not the last group
            if i < len(slide_data) - 1:
                space_needed += date_group_spacing_compact
            
            # Check if we have enough space for the ENTIRE date group
            if current_y + space_needed > y_bottom:
                print(f"⚠ Warning: Date group '{date_group['date']}' with {len(date_group['items'])} items doesn't fit - will move to next slide")
                overflow_items.append(date_group)
                continue  # Skip rendering but save for next slide
            
            # Draw date header - use user_config colors
            if self.source_type == 'mbo':
                date_color = self._get_color('mbo_date_color', config.COLORS['orange'])
                date_text_color = self._get_color('text_color_on_mbo', config.COLORS['white'])
            else:
                date_color = self._get_color('hbo_date_color', config.COLORS['green'])
                date_text_color = self._get_color('text_color_on_hbo', config.COLORS['black'])
            
            self._draw_box_with_text(
                draw,
                date_group['date'],
                column_x,
                current_y,
                column_width,
                self.layout['date_header_height'],
                date_color,
                date_text_color,
                self.fonts['date_header']
            )
            
            current_y += self.layout['date_header_height'] + block_spacing
            
            # Draw items (we know they fit because we checked above) - use user_config colors
            event_box_color = self._get_color('event_box_color', config.COLORS['black'])
            event_text_color = self._get_color('text_color_on_black', config.COLORS['white'])
            
            for item in date_group['items']:
                text = self._format_item_text(item)
                
                # Calculate dynamic height based on text lines
                item_height = self._calculate_block_height(
                    text, 
                    self.layout['institution_block_height'],
                    self.fonts['institution'],
                    column_width,
                    draw
                )
                
                self._draw_box_with_text(
                    draw,
                    text,
                    column_x,
                    current_y,
                    column_width,
                    item_height,
                    event_box_color,
                    event_text_color,
                    self.fonts['institution']
                )
                
                current_y += item_height + block_spacing
            
            # Add extra spacing between date groups
            if i < len(slide_data) - 1:
                current_y += date_group_spacing_compact
        
        return overflow_items  # Return any date_groups that didn't fit
    
    def _render_two_columns(self, draw: ImageDraw, slide_data: List[Dict], content_rect: Tuple[int, int, int, int]) -> List[Dict]:
        """Render content in two columns using content_rect
        Returns: List of date_groups that didn't fit (overflow)
        """
        x_left, y_top, x_right, y_bottom = content_rect
        
        # Apply inset within content_rect
        inset_percent = self.layout.get('column_inset_percent', 0.03)
        inset = int((x_right - x_left) * inset_percent)
        
        # Calculate column gap
        gap_percent = self.layout.get('column_gap_percent', 0.04)
        column_gap = int((x_right - x_left) * gap_percent)
        
        # Calculate column widths
        content_width = (x_right - x_left) - 2 * inset
        available_width = content_width - column_gap
        col_width = available_width // 2
        
        col1_x = x_left + inset
        col2_x = col1_x + col_width + column_gap
        
        # Split data into two columns
        total_items = sum(len(dg['items']) for dg in slide_data)
        target_per_column = (total_items + 1) // 2
        
        col1_data = []
        col2_data = []
        count = 0
        
        for date_group in slide_data:
            items_count = len(date_group['items'])
            if count + items_count <= target_per_column:
                col1_data.append(date_group)
                count += items_count
            else:
                col2_data.append(date_group)
        
        # Render columns and collect overflow
        overflow1 = self._render_column(draw, col1_data, col1_x, y_top, col_width, y_bottom)
        overflow2 = self._render_column(draw, col2_data, col2_x, y_top, col_width, y_bottom)
        
        # Combine overflow from both columns
        return overflow1 + overflow2
    
    def _render_column(self, draw: ImageDraw, column_data: List[Dict], 
                       x: int, start_y: int, width: int, max_y: int) -> List[Dict]:
        """Render a single column of data
        Returns: List of date_groups that didn't fit (overflow)
        """
        current_y = start_y
        date_group_spacing = self.layout.get('date_group_spacing', 20)
        
        # FIRST PASS: Check if all items fit
        total_items = sum(len(dg['items']) for dg in column_data)
        available_height = max_y - start_y
        
        required_space = 0
        for i, dg in enumerate(column_data):
            required_space += self.layout['date_header_height'] + self.layout['block_spacing']
            required_space += len(dg['items']) * (self.layout['institution_block_height'] + self.layout['block_spacing'])
            if i < len(column_data) - 1:
                required_space += date_group_spacing
        
        # Apply dynamic compacting if needed
        compact_factor = 1.0
        if required_space > available_height:
            compact_factor = available_height / required_space
            print(f"⚠ Column warning: {total_items} items don't fit. Applying {compact_factor:.2%} compacting.")
        
        block_spacing = max(2, int(self.layout['block_spacing'] * compact_factor))
        date_group_spacing_compact = max(5, int(date_group_spacing * compact_factor))
        
        overflow_items = []  # Track date_groups that don't fit
        
        for i, date_group in enumerate(column_data):
            # Calculate space needed for this entire date group
            space_needed = self.layout['date_header_height']
            space_needed += block_spacing
            space_needed += len(date_group['items']) * (self.layout['institution_block_height'] + block_spacing)
            
            # Add date group spacing if not the last group
            if i < len(column_data) - 1:
                space_needed += date_group_spacing_compact
            
            # Check if we have enough space for the ENTIRE date group
            if current_y + space_needed > max_y:
                print(f"⚠ Column warning: Date group '{date_group['date']}' doesn't fit - will move to next slide")
                overflow_items.append(date_group)
                continue  # Skip rendering but save for next slide
            
            # Draw date header - use user_config colors
            if self.source_type == 'mbo':
                date_color = self._get_color('mbo_date_color', config.COLORS['orange'])
                date_text_color = self._get_color('text_color_on_mbo', config.COLORS['white'])
            else:
                date_color = self._get_color('hbo_date_color', config.COLORS['green'])
                date_text_color = self._get_color('text_color_on_hbo', config.COLORS['black'])
            
            self._draw_box_with_text(
                draw,
                date_group['date'],
                x,
                current_y,
                width,
                self.layout['date_header_height'],
                date_color,
                date_text_color,
                self.fonts['date_header']
            )
            
            current_y += self.layout['date_header_height'] + block_spacing
            
            # Draw items (we know they fit because we checked above) - use user_config colors
            event_box_color = self._get_color('event_box_color', config.COLORS['black'])
            event_text_color = self._get_color('text_color_on_black', config.COLORS['white'])
            
            for item in date_group['items']:
                text = self._format_item_text(item)
                
                # Calculate dynamic height based on text lines
                item_height = self._calculate_block_height(
                    text,
                    self.layout['institution_block_height'],
                    self.fonts['institution'],
                    width,
                    draw
                )
                
                self._draw_box_with_text(
                    draw,
                    text,
                    x,
                    current_y,
                    width,
                    item_height,
                    event_box_color,
                    event_text_color,
                    self.fonts['institution']
                )
                
                current_y += item_height + block_spacing
            
            # Add extra spacing between date groups
            if i < len(column_data) - 1:
                current_y += date_group_spacing_compact
        
        return overflow_items  # Return any date_groups that didn't fit
    
    def _format_item_text(self, item: Dict) -> str:
        """Format item text based on source type"""
        source = item['source']
        format_template = config.CSV_MAPPINGS[source]['format']
        
        return format_template.format(
            institution=item['institution'],
            event_type=item['event_type'],
            location=item['location']
        )


def render_slides(slides_data: List[List[Dict]], source_type: str, 
                 output_folder: str, generate_landscape: bool = True, 
                 generate_portrait: bool = True, auto_overflow: bool = True) -> List[str]:
    """
    Main rendering function with automatic overflow handling per orientation
    
    Args:
        slides_data: List of slides with date groups
        source_type: 'mbo' or 'hbo'
        output_folder: Where to save generated images
        generate_landscape: Whether to generate landscape slides
        generate_portrait: Whether to generate portrait slides
        auto_overflow: If True, automatically create new slides for overflow items.
                      If False, overflow items are ignored.
    
    Returns: List of generated file paths
    """
    generated_files = []
    
    # Determine if we should show banner (only for HBO)
    show_banner = source_type == 'hbo'
    
    # Process LANDSCAPE separately with overflow handling
    if generate_landscape:
        landscape_slides = list(slides_data)  # Start with initial slides
        slide_idx = 0
        
        while slide_idx < len(landscape_slides):
            slide_data = landscape_slides[slide_idx]
            actual_slide_number = slide_idx + 1
            
            renderer = SlideRenderer('landscape', source_type, show_banner)
            img, overflow = renderer.render_slide(slide_data, actual_slide_number)
            
            # Save the rendered slide
            filename = config.OUTPUT['filename_template'].format(
                orientation='landscape',
                number=actual_slide_number
            )
            filepath = os.path.join(output_folder, filename)
            img.save(filepath, config.OUTPUT['format'], quality=config.OUTPUT['quality'])
            generated_files.append(filepath)
            
            # Handle overflow: create new landscape slide if needed (only if auto_overflow is enabled)
            if overflow and auto_overflow:
                total_overflow_items = sum(len(dg['items']) for dg in overflow)
                print(f"📄 Landscape slide {actual_slide_number} overflow: {total_overflow_items} items moved to new slide")
                landscape_slides.insert(slide_idx + 1, overflow)
            elif overflow and not auto_overflow:
                total_overflow_items = sum(len(dg['items']) for dg in overflow)
                print(f"⚠️  Landscape slide {actual_slide_number}: {total_overflow_items} items niet getoond (overflow uitgeschakeld)")
            
            slide_idx += 1
        
        # Report if extra slides were created
        if auto_overflow:
            extra_landscape = len(landscape_slides) - len(slides_data)
            if extra_landscape > 0:
                print(f"✨ Created {extra_landscape} additional LANDSCAPE slide(s) to fit all content")
    
    # Process PORTRAIT separately with overflow handling
    if generate_portrait:
        portrait_slides = list(slides_data)  # Start with initial slides
        slide_idx = 0
        
        while slide_idx < len(portrait_slides):
            slide_data = portrait_slides[slide_idx]
            actual_slide_number = slide_idx + 1
            
            # Limit portrait to max 10 items for better readability
            portrait_slide_data = _limit_portrait_items(slide_data, 
                                                       config.DATA.get('max_items_portrait', 10))
            
            renderer = SlideRenderer('portrait', source_type, show_banner)
            img, overflow = renderer.render_slide(portrait_slide_data, actual_slide_number)
            
            filename = config.OUTPUT['filename_template'].format(
                orientation='portrait',
                number=actual_slide_number
            )
            filepath = os.path.join(output_folder, filename)
            img.save(filepath, config.OUTPUT['format'], quality=config.OUTPUT['quality'])
            generated_files.append(filepath)
            
            # Handle overflow: create new portrait slide if needed (only if auto_overflow is enabled)
            if overflow and auto_overflow:
                total_overflow_items = sum(len(dg['items']) for dg in overflow)
                print(f"📄 Portrait slide {actual_slide_number} overflow: {total_overflow_items} items moved to new slide")
                portrait_slides.insert(slide_idx + 1, overflow)
            elif overflow and not auto_overflow:
                total_overflow_items = sum(len(dg['items']) for dg in overflow)
                print(f"⚠️  Portrait slide {actual_slide_number}: {total_overflow_items} items niet getoond (overflow uitgeschakeld)")
            
            slide_idx += 1
        
        # Report if extra slides were created
        if auto_overflow:
            extra_portrait = len(portrait_slides) - len(slides_data)
            if extra_portrait > 0:
                print(f"✨ Created {extra_portrait} additional PORTRAIT slide(s) to fit all content")
    
    return generated_files


def _limit_portrait_items(slide_data: List[Dict], max_items: int) -> List[Dict]:
    """Limit number of items for portrait orientation"""
    limited_data = []
    item_count = 0
    
    for date_group in slide_data:
        items_in_group = len(date_group['items'])
        
        if item_count + items_in_group <= max_items:
            # Add entire group
            limited_data.append(date_group)
            item_count += items_in_group
        elif item_count < max_items:
            # Add partial group to reach max
            remaining = max_items - item_count
            limited_group = {
                'date': date_group['date'],
                'items': date_group['items'][:remaining]
            }
            limited_data.append(limited_group)
            break
        else:
            # Already at max
            break
    
    return limited_data
