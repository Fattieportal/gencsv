"""
CSV Parser Module
Handles CSV file reading and column detection for MBO and HBO sources
"""

import pandas as pd
from typing import Dict, List, Tuple
import config


class CSVParser:
    """Parse CSV files from different sources (MBO/HBO)"""
    
    def __init__(self, csv_path: str):
        self.csv_path = csv_path
        self.df = None
        self.source_type = None
        
    def load(self) -> Tuple[pd.DataFrame, str]:
        """
        Load CSV file and detect source type
        Returns: (DataFrame, source_type)
        """
        # Try to read CSV with semicolon delimiter
        try:
            self.df = pd.read_csv(self.csv_path, delimiter=';', encoding='utf-8')
        except UnicodeDecodeError:
            # Try alternative encodings
            self.df = pd.read_csv(self.csv_path, delimiter=';', encoding='latin-1')
        
        # Detect source type based on column structure
        self.source_type = self._detect_source_type()
        
        return self.df, self.source_type
    
    def _detect_source_type(self) -> str:
        """
        Detect if CSV is from MBO or HBO source based on columns
        MBO: Datum | Opleiding | Locatie | Wat te doen?
        HBO: Wat te doen? | Opleiding | Datum | Locatie
        """
        columns = list(self.df.columns)
        
        # Check if first column is 'Datum' (MBO pattern)
        if columns[0].strip().lower() == 'datum':
            return 'mbo'
        # Check if first column is 'Wat te doen?' (HBO pattern)
        elif 'wat te doen' in columns[0].strip().lower():
            return 'hbo'
        else:
            # Default to HBO if unclear
            return 'hbo'
    
    def normalize(self) -> pd.DataFrame:
        """
        Normalize DataFrame to consistent column names
        Returns DataFrame with columns: date, institution, location, event_type
        """
        mapping = config.CSV_MAPPINGS[self.source_type]
        
        # Create normalized DataFrame
        normalized_df = pd.DataFrame()
        
        # Map columns
        for col in self.df.columns:
            col_clean = col.strip()
            if col_clean == mapping['date']:
                normalized_df['date'] = self.df[col]
            elif col_clean == mapping['institution']:
                normalized_df['institution'] = self.df[col]
            elif col_clean == mapping['location']:
                normalized_df['location'] = self.df[col]
            elif col_clean == mapping['event_type']:
                normalized_df['event_type'] = self.df[col]
        
        # Add source type for later formatting
        normalized_df['source'] = self.source_type
        
        return normalized_df


def parse_csv(csv_path: str) -> Tuple[pd.DataFrame, str]:
    """
    Main function to parse CSV file
    Returns: (normalized_df, source_type)
    """
    parser = CSVParser(csv_path)
    df, source_type = parser.load()
    normalized_df = parser.normalize()
    
    return normalized_df, source_type
