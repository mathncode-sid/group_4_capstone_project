"""
Data loader and preprocessing module for the agricultural AI system.
"""

import pandas as pd
import numpy as np
from pathlib import Path


class DataLoader:
    """Load and preprocess agricultural data."""
    
    def __init__(self, csv_path: str = None):
        """Initialize with path to CSV file."""
        if csv_path is None:
            # Default to the dataset in the same directory
            csv_path = Path(__file__).parent / "full_synthetic_agri_system.csv"
        
        self.csv_path = csv_path
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Load and clean the CSV data."""
        try:
            self.df = pd.read_csv(self.csv_path)
            print(f"✓ Loaded {len(self.df)} farm records")
            print(f"✓ Columns: {len(self.df.columns)}")
            return self.df
        except Exception as e:
            print(f"✗ Error loading data: {e}")
            return None
    
    def get_summary(self):
        """Get summary statistics of the dataset."""
        if self.df is None:
            return None
        
        summary = {
            "total_farms": len(self.df),
            "regions": self.df['region'].unique().tolist(),
            "crops": self.df['crop'].unique().tolist(),
            "diseases": self.df['disease'].unique().tolist(),
            "interventions": self.df['intervention'].unique().tolist(),
            "avg_profit": self.df['profit'].mean(),
            "avg_revenue": self.df['revenue'].mean(),
            "regions_count": self.df['region'].value_counts().to_dict(),
            "disease_count": self.df['disease'].value_counts().to_dict(),
        }
        return summary
    
    def get_farm_by_id(self, farm_id: int):
        """Get a specific farm's data."""
        return self.df[self.df['farm_id'] == farm_id].iloc[0] if farm_id in self.df['farm_id'].values else None
    
    def get_farms_by_crop(self, crop: str):
        """Filter farms by crop type."""
        return self.df[self.df['crop'] == crop]
    
    def get_farms_by_region(self, region: str):
        """Filter farms by region."""
        return self.df[self.df['region'] == region]
    
    def get_farms_by_disease(self, disease: str):
        """Filter farms by disease."""
        return self.df[self.df['disease'] == disease]


if __name__ == "__main__":
    loader = DataLoader()
    summary = loader.get_summary()
    
    print("\n" + "="*50)
    print("DATASET SUMMARY")
    print("="*50)
    print(f"Total Farms: {summary['total_farms']}")
    print(f"\nRegions: {summary['regions']}")
    print(f"  Distribution: {summary['regions_count']}")
    print(f"\nCrops: {summary['crops']}")
    print(f"\nDiseases: {summary['diseases']}")
    print(f"  Prevalence: {summary['disease_count']}")
    print(f"\nInterventions: {summary['interventions']}")
    print(f"\nFinancial Metrics:")
    print(f"  Avg Revenue: ksh {summary['avg_revenue']:,.0f}")
    print(f"  Avg Profit: ksh {summary['avg_profit']:,.0f}")
