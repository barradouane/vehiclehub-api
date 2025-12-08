#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Data Loader Service
Loads and manages vehicle data for the API
Implements caching, validation, and efficient loading
"""

import json
import os
import logging
from typing import List, Dict, Optional
from datetime import datetime
import hashlib

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataLoader:
    """Handles data loading with caching and validation"""
    
    def __init__(self, data_file: str):
        self.data_file = data_file
        self.data = []
        self.metadata = {}
        self.cache_file = data_file.replace('.json', '.cache.json')
    
    def load(self) -> bool:
        """Load vehicle data from JSON file"""
        
        try:
            logger.info(f"Loading data from: {self.data_file}")
            
            if not os.path.exists(self.data_file):
                logger.error(f"File not found: {self.data_file}")
                return False
            
            # Check file size
            file_size = os.path.getsize(self.data_file) / (1024 * 1024)
            logger.info(f"File size: {file_size:.2f} MB")
            
            # Load JSON
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
            
            logger.info(f"Loaded {len(self.data)} vehicles")
            
            # Generate metadata
            self._generate_metadata()
            
            return True
            
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            return False
    
    def _generate_metadata(self):
        """Generate metadata from loaded data"""
        
        try:
            self.metadata = {
                "total_vehicles": len(self.data),
                "unique_brands": len(set(v.get("Marque", "Unknown") for v in self.data)),
                "unique_models": len(set(v.get("Modele", "Unknown") for v in self.data)),
                "year_range": {
                    "min": min(int(v.get("Annee", 2020)) for v in self.data if v.get("Annee", "").isdigit()) if self.data else None,
                    "max": max(int(v.get("Annee", 2020)) for v in self.data if v.get("Annee", "").isdigit()) if self.data else None
                },
                "fuels": list(set(v.get("Carburant", "Unknown") for v in self.data)),
                "configs": list(set(v.get("Config", "Unknown") for v in self.data)),
                "loaded_at": datetime.now().isoformat(),
                "file_hash": self._get_file_hash()
            }
            
            logger.info(f"Metadata: {self.metadata['unique_brands']} brands, {self.metadata['unique_models']} models")
            
        except Exception as e:
            logger.warning(f"Error generating metadata: {str(e)}")
    
    def _get_file_hash(self) -> str:
        """Get file hash for integrity checking"""
        
        try:
            with open(self.data_file, 'rb') as f:
                return hashlib.md5(f.read()).hexdigest()
        except:
            return ""
    
    def get_all(self) -> List[Dict]:
        """Get all vehicles"""
        return self.data
    
    def get_by_brand(self, brand: str) -> List[Dict]:
        """Get vehicles by brand"""
        return [v for v in self.data if v.get("Marque", "").lower() == brand.lower()]
    
    def get_by_model(self, brand: str, model: str) -> List[Dict]:
        """Get vehicles by brand and model"""
        return [v for v in self.data 
                if v.get("Marque", "").lower() == brand.lower() 
                and v.get("Modele", "").lower() == model.lower()]
    
    def get_by_year(self, year: int) -> List[Dict]:
        """Get vehicles by year"""
        return [v for v in self.data if v.get("Annee", "") == str(year)]
    
    def search(self, query: str) -> List[Dict]:
        """Search vehicles by query"""
        query_lower = query.lower()
        return [v for v in self.data 
                if query_lower in v.get("Marque", "").lower() 
                or query_lower in v.get("Modele", "").lower()]
    
    def get_metadata(self) -> Dict:
        """Get metadata"""
        return self.metadata
    
    def export_summary(self, filepath: str) -> bool:
        """Export data summary"""
        
        try:
            summary = {
                "metadata": self.metadata,
                "sample_vehicles": self.data[:5] if self.data else []
            }
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(summary, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Summary exported to: {filepath}")
            return True
            
        except Exception as e:
            logger.error(f"Error exporting summary: {str(e)}")
            return False


class DataCache:
    """Implements caching for frequently accessed data"""
    
    def __init__(self, ttl_seconds: int = 3600):
        self.cache = {}
        self.ttl = ttl_seconds
        self.timestamps = {}
    
    def get(self, key: str) -> Optional[List[Dict]]:
        """Get cached data"""
        
        if key not in self.cache:
            return None
        
        # Check TTL
        import time
        if time.time() - self.timestamps[key] > self.ttl:
            del self.cache[key]
            del self.timestamps[key]
            return None
        
        return self.cache[key]
    
    def set(self, key: str, data: List[Dict]):
        """Set cached data"""
        
        import time
        self.cache[key] = data
        self.timestamps[key] = time.time()
    
    def clear(self):
        """Clear all cache"""
        self.cache.clear()
        self.timestamps.clear()


class VehicleDatabase:
    """Complete vehicle database with caching"""
    
    def __init__(self, data_file: str):
        self.loader = DataLoader(data_file)
        self.cache = DataCache(ttl_seconds=3600)  # 1 hour TTL
        self.data = []
        self.is_loaded = False
    
    def initialize(self) -> bool:
        """Initialize database"""
        
        logger.info("Initializing vehicle database...")
        
        if not self.loader.load():
            return False
        
        self.data = self.loader.get_all()
        self.is_loaded = True
        
        logger.info("[OK] Database initialized")
        return True
    
    def query_all(self) -> List[Dict]:
        """Query all vehicles"""
        
        cache_key = "all_vehicles"
        cached = self.cache.get(cache_key)
        
        if cached:
            logger.info("Using cached data for all_vehicles")
            return cached
        
        result = self.loader.get_all()
        self.cache.set(cache_key, result)
        return result
    
    def query_brand(self, brand: str) -> List[Dict]:
        """Query by brand with caching"""
        
        cache_key = f"brand_{brand.lower()}"
        cached = self.cache.get(cache_key)
        
        if cached:
            return cached
        
        result = self.loader.get_by_brand(brand)
        self.cache.set(cache_key, result)
        return result
    
    def query_model(self, brand: str, model: str) -> List[Dict]:
        """Query by model with caching"""
        
        cache_key = f"model_{brand.lower()}_{model.lower()}"
        cached = self.cache.get(cache_key)
        
        if cached:
            return cached
        
        result = self.loader.get_by_model(brand, model)
        self.cache.set(cache_key, result)
        return result
    
    def get_stats(self) -> Dict:
        """Get database statistics"""
        
        return {
            "is_loaded": self.is_loaded,
            "total_vehicles": len(self.data),
            "metadata": self.loader.get_metadata(),
            "cache_size": len(self.cache.cache)
        }


def main():
    """Main test"""
    
    logger.info("=" * 60)
    logger.info("Vehicle Data Loader - Test")
    logger.info("=" * 60)
    
    # Initialize database with absolute path
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(os.path.dirname(script_dir), "Output", "data.json")
    
    db = VehicleDatabase(data_file)
    
    if not db.initialize():
        logger.error("Failed to initialize database")
        return False
    
    # Test queries
    stats = db.get_stats()
    logger.info(f"Database stats: {stats}")
    
    # Query by brand
    bmws = db.query_brand("BMW")
    logger.info(f"BMW vehicles: {len(bmws)}")
    
    # Export summary
    summary_file = os.path.join(os.path.dirname(script_dir), "Output", "data_summary.json")
    db.loader.export_summary(summary_file)
    
    logger.info("[OK] Loader test complete!")
    return True


if __name__ == "__main__":
    main()
