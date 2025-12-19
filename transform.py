"""
Data Transformation Module
Handles date parsing, cleaning, sorting, and grouping
"""

import pandas as pd
from datetime import datetime
import locale
import re
from typing import List, Dict
import config


class DataTransformer:
    """Transform and clean open days data"""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        # Set Dutch locale for date formatting
        try:
            locale.setlocale(locale.LC_TIME, 'nl_NL.UTF-8')
        except:
            try:
                locale.setlocale(locale.LC_TIME, 'nl_NL')
            except:
                try:
                    locale.setlocale(locale.LC_TIME, 'Dutch_Netherlands.1252')
                except:
                    # Fallback - will use English
                    pass
    
    def clean_data(self) -> pd.DataFrame:
        """Clean and normalize all data fields"""
        # Remove rows with missing critical data
        self.df = self.df.dropna(subset=['date', 'institution'])
        
        # Clean whitespace
        for col in self.df.columns:
            if self.df[col].dtype == 'object':
                self.df[col] = self.df[col].str.strip()
        
        # Handle empty locations
        self.df['location'] = self.df['location'].fillna('')
        self.df['event_type'] = self.df['event_type'].fillna('Open dag')
        
        return self.df
    
    def parse_dates(self) -> pd.DataFrame:
        """
        Parse date strings to datetime objects
        Handles formats like:
        - "19 december"
        - "vrijdag 16 januari 2026"
        - "15 december t/m 13 november 2026" (use start date only)
        """
        def parse_single_date(date_str):
            if pd.isna(date_str) or date_str == '':
                return None
            
            date_str = str(date_str).strip()
            
            # Handle date ranges (t/m) - take only start date
            if 't/m' in date_str.lower():
                date_str = date_str.split('t/m')[0].strip()
            
            # Remove weekday names (vrijdag, zaterdag, etc.)
            weekdays = ['maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag', 'zondag']
            for day in weekdays:
                date_str = re.sub(rf'\b{day}\b', '', date_str, flags=re.IGNORECASE).strip()
            
            # Extract day and month
            # Pattern: "16 januari" or "16 januari 2026"
            match = re.search(r'(\d{1,2})\s+(\w+)(?:\s+(\d{4}))?', date_str)
            if not match:
                return None
            
            day = int(match.group(1))
            month_name = match.group(2).lower()
            year = int(match.group(3)) if match.group(3) else 2026  # Default to 2026
            
            # Dutch month mapping
            months = {
                'januari': 1, 'februari': 2, 'maart': 3, 'april': 4,
                'mei': 5, 'juni': 6, 'juli': 7, 'augustus': 8,
                'september': 9, 'oktober': 10, 'november': 11, 'december': 12
            }
            
            month = months.get(month_name)
            if not month:
                return None
            
            try:
                return datetime(year, month, day)
            except ValueError:
                return None
        
        self.df['date_parsed'] = self.df['date'].apply(parse_single_date)
        
        # Remove rows where date parsing failed
        self.df = self.df.dropna(subset=['date_parsed'])
        
        return self.df
    
    def sort_by_date(self) -> pd.DataFrame:
        """Sort data chronologically"""
        self.df = self.df.sort_values('date_parsed').reset_index(drop=True)
        return self.df
    
    def format_date_headers(self) -> pd.DataFrame:
        """
        Format dates for display
        Output: "Vrijdag 19 december" (no year)
        """
        def format_date(dt):
            if pd.isna(dt):
                return ''
            
            try:
                # Format with Dutch locale
                formatted = dt.strftime('%A %d %B')
                # Capitalize first letter
                formatted = formatted[0].upper() + formatted[1:]
                return formatted
            except:
                # Fallback to basic format
                months_nl = {
                    1: 'januari', 2: 'februari', 3: 'maart', 4: 'april',
                    5: 'mei', 6: 'juni', 7: 'juli', 8: 'augustus',
                    9: 'september', 10: 'oktober', 11: 'november', 12: 'december'
                }
                weekdays_nl = {
                    0: 'Maandag', 1: 'Dinsdag', 2: 'Woensdag', 3: 'Donderdag',
                    4: 'Vrijdag', 5: 'Zaterdag', 6: 'Zondag'
                }
                
                weekday = weekdays_nl.get(dt.weekday(), '')
                day = dt.day
                month = months_nl.get(dt.month, '')
                
                return f"{weekday} {day} {month}"
        
        self.df['date_formatted'] = self.df['date_parsed'].apply(format_date)
        return self.df
    
    def group_by_date(self) -> List[Dict]:
        """
        Group items by date
        Returns: List of dicts with structure:
        [
            {
                'date': 'Vrijdag 19 december',
                'items': [
                    {'institution': '...', 'location': '...', 'event_type': '...', 'source': 'mbo'},
                    ...
                ]
            },
            ...
        ]
        """
        grouped_data = []
        
        for date_formatted, group in self.df.groupby('date_formatted', sort=False):
            date_items = {
                'date': date_formatted,
                'items': []
            }
            
            for _, row in group.iterrows():
                date_items['items'].append({
                    'institution': row['institution'],
                    'location': row['location'],
                    'event_type': row['event_type'],
                    'source': row['source']
                })
            
            grouped_data.append(date_items)
        
        return grouped_data
    
    def limit_items(self, grouped_data: List[Dict], max_items: int) -> List[List[Dict]]:
        """
        Split data into slides with max_items limit
        Returns: List of slides, each slide is a list of date groups
        """
        slides = []
        current_slide = []
        current_count = 0
        
        for date_group in grouped_data:
            items_in_group = len(date_group['items'])
            
            # Check if adding this group exceeds the limit
            if current_count + items_in_group > max_items and current_slide:
                # Start new slide
                slides.append(current_slide)
                current_slide = []
                current_count = 0
            
            current_slide.append(date_group)
            current_count += items_in_group
        
        # Add last slide
        if current_slide:
            slides.append(current_slide)
        
        return slides


def transform_data(df: pd.DataFrame, max_items_per_slide: int = 14) -> List[List[Dict]]:
    """
    Main transformation function
    Returns: List of slides with grouped data
    """
    transformer = DataTransformer(df)
    
    # Apply transformations
    transformer.clean_data()
    transformer.parse_dates()
    transformer.sort_by_date()
    transformer.format_date_headers()
    
    # Group and limit
    grouped_data = transformer.group_by_date()
    slides = transformer.limit_items(grouped_data, max_items_per_slide)
    
    return slides
