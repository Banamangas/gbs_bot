"""
Great Buildings data loader and access functions.
Handles loading and querying the GB JSON data.
"""

import json
import os
from typing import Dict, List, Optional, Any
from difflib import get_close_matches


class GBData:
    """Handles Great Buildings data loading and access."""
    
    def __init__(self, json_file_path: str = "gbs-3571d88.json"):
        """Initialize with JSON file path."""
        self.json_file_path = json_file_path
        self.data = None
        self.gbs = None
        self.gbs_data = None
        self.gb_list = None
        self._load_data()
    
    def _load_data(self):
        """Load and parse the JSON data."""
        try:
            with open(self.json_file_path, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
            
            self.gbs = self.data.get('gbs', {})
            self.gbs_data = self.data.get('gbsData', {})
            self.gb_list = self.data.get('gbList', [])
            
            from translations import translate_text
            print(translate_text("Loaded {} Great Buildings from {}", len(self.gbs), self.json_file_path))
            
        except FileNotFoundError:
            raise FileNotFoundError(f"JSON file not found: {self.json_file_path}")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in {self.json_file_path}: {e}")
    
    def get_gb_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        """Get GB data by name with fuzzy matching."""
        # Direct match first
        if name in self.gbs:
            return self.gbs[name]
        
        # Fuzzy match
        gb_names = list(self.gbs.keys())
        matches = get_close_matches(name, gb_names, n=1, cutoff=0.6)
        
        if matches:
            return self.gbs[matches[0]]
        
        return None
    
    def get_gb_names(self) -> List[str]:
        """Get list of all GB names."""
        return list(self.gbs.keys())
    
    def get_gbs_by_age(self, age: str = None) -> List[str]:
        """Get GB names filtered by age."""
        if age is None:
            return self.get_gb_names()
        
        for age_group in self.gb_list:
            if age_group.get('key') == age:
                return age_group.get('gbs', [])
        
        return []
    
    def get_ages(self) -> List[str]:
        """Get list of all ages."""
        return [age_group.get('key') for age_group in self.gb_list]
    
    def get_gb_level_data(self, gb_name: str, level: int) -> Optional[Dict[str, Any]]:
        """Get specific level data for a GB."""
        # Get detailed GB data from gbsData section
        gb_data = self.gbs_data.get(gb_name)
        if not gb_data:
            return None
        
        levels = gb_data.get('levels', [])
        if 1 <= level <= len(levels):
            return levels[level - 1]
        
        return None
    
    def get_gb_basic_info(self, gb_name: str) -> Optional[Dict[str, Any]]:
        """Get basic GB information (age, size, build cost)."""
        # Get basic info from gbs section
        basic_gb_data = self.gbs.get(gb_name)
        if not basic_gb_data:
            return None
        
        # Get detailed info from gbsData section
        detailed_gb_data = self.gbs_data.get(gb_name, {})
        
        return {
            'name': gb_name,
            'age': basic_gb_data.get('age', 'Unknown'),
            'size': detailed_gb_data.get('size', {}),
            'buildCost': detailed_gb_data.get('buildCost', {}),
            'key': basic_gb_data.get('key', gb_name)
        }
    
    def get_gb_rewards(self, gb_name: str, level: int) -> Optional[List[Dict[str, Any]]]:
        """Get reward positions for a specific GB level."""
        level_data = self.get_gb_level_data(gb_name, level)
        if not level_data:
            return None
        
        return level_data.get('reward', [])
    
    def get_gb_level_cost(self, gb_name: str, level: int) -> Optional[int]:
        """Get FP cost for a specific GB level."""
        level_data = self.get_gb_level_data(gb_name, level)
        if not level_data:
            return None
        
        return level_data.get('cost', 0)
    
    def get_gb_reward_at_position(self, gb_name: str, level: int, position: int) -> Optional[Dict[str, Any]]:
        """Get reward data for a specific position (1-5)."""
        rewards = self.get_gb_rewards(gb_name, level)
        if not rewards or not (1 <= position <= len(rewards)):
            return None
        
        return rewards[position - 1]
    
    def search_gb_names(self, query: str, limit: int = 10) -> List[str]:
        """Search for GB names matching a query."""
        gb_names = self.get_gb_names()
        query_lower = query.lower()
        
        # Exact matches first
        exact_matches = [name for name in gb_names if query_lower in name.lower()]
        
        # Fuzzy matches
        fuzzy_matches = get_close_matches(query, gb_names, n=limit, cutoff=0.5)
        
        # Combine and deduplicate
        all_matches = exact_matches + fuzzy_matches
        unique_matches = list(dict.fromkeys(all_matches))  # Preserve order
        
        return unique_matches[:limit]


# Global instance
gb_data = None

def initialize_gb_data(json_file_path: str = "gbs-3571d88.json"):
    """Initialize the global GB data instance."""
    global gb_data
    gb_data = GBData(json_file_path)
    return gb_data

def get_gb_data() -> GBData:
    """Get the global GB data instance."""
    if gb_data is None:
        raise RuntimeError("GB data not initialized. Call initialize_gb_data() first.")
    return gb_data
