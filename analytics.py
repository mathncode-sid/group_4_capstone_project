"""
Analytics module - insights and analysis functions for the agricultural system.
"""

import pandas as pd
import numpy as np
from typing import Dict, List


class FarmAnalytics:
    """Aggregated analytics and insights."""
    
    def __init__(self, df: pd.DataFrame):
        """Initialize with dataframe."""
        self.df = df.copy()
    
    def disease_severity_analysis(self) -> Dict:
        """Analyze disease severity patterns."""
        return {
            'by_disease': self.df.groupby('disease')['severity'].agg(['mean', 'min', 'max', 'median', 'count']),
            'by_crop': self.df.groupby(['crop', 'disease'])['severity'].mean().unstack(fill_value=0),
            'by_region': self.df.groupby(['region', 'disease'])['severity'].mean().unstack(fill_value=0),
        }
    
    def intervention_effectiveness(self) -> pd.DataFrame:
        """Analyze intervention effectiveness rates."""
        # Calculate actual effectiveness (yield improvement / original yield)
        self.df['actual_improvement_pct'] = (
            (self.df['yield_with_treatment'] - self.df['yield_no_treatment']) / 
            self.df['yield_no_treatment']
        ).fillna(0)
        
        effectiveness = self.df.groupby(['intervention', 'disease']).agg({
            'cost': 'mean',
            'effectiveness': 'mean',
            'actual_improvement_pct': 'mean',
            'profit': 'mean',
            'revenue': 'mean'
        }).round(2)
        
        return effectiveness
    
    def roi_analysis(self) -> Dict:
        """Analyze ROI of different interventions."""
        # Calculate treatment ROI
        treated = self.df[self.df['intervention'] != 'none'].copy()
        untreated = self.df[self.df['intervention'] == 'none'].copy()
        
        treated['roi'] = (treated['profit'] / treated['cost']).fillna(0)
        
        return {
            'avg_roi_by_intervention': treated.groupby('intervention')['roi'].mean(),
            'treated_avg_profit': treated['profit'].mean(),
            'untreated_avg_profit': untreated['profit'].mean(),
            'profit_difference': treated['profit'].mean() - untreated['profit'].mean(),
            'treatment_adoption_rate': len(treated) / len(self.df),
        }
    
    def post_harvest_analysis(self) -> Dict:
        """Analyze post-harvest loss patterns."""
        return {
            'avg_loss_by_crop': self.df.groupby('crop')['post_harvest_loss_pct'].mean(),
            'avg_loss_by_storage_duration': self.df.groupby('storage_days')['post_harvest_loss_pct'].mean(),
            'correlation_storage_loss': self.df['storage_days'].corr(self.df['post_harvest_loss_pct']),
            'optimal_storage_days': self.df.loc[self.df['post_harvest_loss_pct'].idxmin(), 'storage_days'],
        }
    
    def market_insights(self) -> Dict:
        """Analyze market price patterns."""
        self.df['price_change'] = self.df['price_future'] - self.df['price_now']
        self.df['price_change_pct'] = (self.df['price_change'] / self.df['price_now'] * 100).fillna(0)
        
        return {
            'avg_current_price': self.df['price_now'].mean(),
            'avg_future_price': self.df['price_future'].mean(),
            'predicted_price_change_pct': self.df['price_change_pct'].mean(),
            'price_volatility': self.df['price_now'].std(),
            'by_crop': {
                'current_price': self.df.groupby('crop')['price_now'].mean(),
                'future_price': self.df.groupby('crop')['price_future'].mean(),
                'expected_change_pct': self.df.groupby('crop')['price_change_pct'].mean(),
            },
            'by_region': {
                'current_price': self.df.groupby('region')['price_now'].mean(),
                'future_price': self.df.groupby('region')['price_future'].mean(),
                'expected_change_pct': self.df.groupby('region')['price_change_pct'].mean(),
            }
        }
    
    def regional_insights(self, region: str) -> Dict:
        """Get insights for a specific region."""
        region_data = self.df[self.df['region'] == region]
        
        return {
            'farm_count': len(region_data),
            'avg_profitability': region_data['profit'].mean(),
            'popular_crops': region_data['crop'].value_counts().to_dict(),
            'common_diseases': region_data['disease'].value_counts().to_dict(),
            'avg_yield': region_data[['yield_with_treatment', 'yield_no_treatment']].mean().to_dict(),
            'market_price': region_data['price_now'].mean(),
            'treatment_rate': (region_data['intervention'] != 'none').sum() / len(region_data),
        }
    
    def crop_focused_analysis(self, crop: str) -> Dict:
        """Get detailed analysis for a specific crop."""
        crop_data = self.df[self.df['crop'] == crop]
        
        # Disease prevalence for this crop
        disease_stats = crop_data.groupby('disease').agg({
            'severity': ['mean', 'min', 'max'],
            'cost': 'mean',
            'effectiveness': 'mean',
            'yield_with_treatment': 'mean',
            'yield_no_treatment': 'mean'
        })
        
        return {
            'farm_count': len(crop_data),
            'avg_profit': crop_data['profit'].mean(),
            'avg_revenue': crop_data['revenue'].mean(),
            'disease_prevalence': crop_data['disease'].value_counts().to_dict(),
            'avg_acreage': crop_data['acreage'].mean(),
            'regional_distribution': crop_data['region'].value_counts().to_dict(),
            'disease_details': disease_stats,
            'treatment_effectiveness': crop_data.groupby('disease')['effectiveness'].mean(),
            'yield_by_treatment': crop_data.groupby('intervention')['yield_with_treatment'].mean(),
        }
    
    def risk_assessment(self) -> Dict:
        """Assess risk levels across farms."""
        high_risk = self.df[self.df['severity'] >= 0.7]
        medium_risk = self.df[(self.df['severity'] >= 0.4) & (self.df['severity'] < 0.7)]
        low_risk = self.df[self.df['severity'] < 0.4]
        
        return {
            'high_risk_farms': len(high_risk),
            'medium_risk_farms': len(medium_risk),
            'low_risk_farms': len(low_risk),
            'high_risk_pct': len(high_risk) / len(self.df),
            'high_risk_details': {
                'diseases': high_risk['disease'].value_counts().to_dict(),
                'regions': high_risk['region'].value_counts().to_dict(),
                'avg_profit': high_risk['profit'].mean(),
            },
            'untreated_high_severity': len(high_risk[high_risk['intervention'] == 'none']),
        }
    
    def get_recommendations_summary(self, recommendations_df: pd.DataFrame) -> Dict:
        """Summarize treatment recommendations."""
        return {
            'total_recommendations': len(recommendations_df),
            'treat_count': len(recommendations_df[recommendations_df['action'] == 'TREAT']),
            'wait_count': len(recommendations_df[recommendations_df['action'] == 'WAIT']),
            'monitor_count': len(recommendations_df[recommendations_df['action'] == 'MONITOR']),
            'avg_roi': recommendations_df['roi_percentage'].mean(),
            'high_risk_count': len(recommendations_df[recommendations_df['risk_level'] == 'HIGH']),
            'treatment_rate_pct': (len(recommendations_df[recommendations_df['action'] == 'TREAT']) / 
                                   len(recommendations_df) * 100),
        }


class ComparisonAnalysis:
    """Compare scenarios and alternatives."""
    
    @staticmethod
    def compare_management_strategies(df: pd.DataFrame) -> pd.DataFrame:
        """Compare different management strategies."""
        strategies = []
        
        # Strategy 1: Treat all high-severity cases
        high_severity = df[df['severity'] >= 0.7]
        strategies.append({
            'strategy': 'Treat all high-severity',
            'farms_treated': len(high_severity),
            'avg_profit': high_severity['profit'].mean(),
            'total_cost': high_severity['cost'].sum(),
        })
        
        # Strategy 2: Treat only profitable cases
        profitable = df[(df['profit'] - df['cost']) > 0]
        strategies.append({
            'strategy': 'Treat only profitable',
            'farms_treated': len(profitable),
            'avg_profit': profitable['profit'].mean(),
            'total_cost': profitable['cost'].sum(),
        })
        
        # Strategy 3: No treatment
        strategies.append({
            'strategy': 'No treatment',
            'farms_treated': 0,
            'avg_profit': df['yield_no_treatment'].mean() * df['price_now'].mean(),
            'total_cost': 0,
        })
        
        return pd.DataFrame(strategies)


if __name__ == "__main__":
    from data_loader import DataLoader
    
    # Load data
    loader = DataLoader()
    df = loader.df
    
    # Run analytics
    analytics = FarmAnalytics(df)
    
    print("\n" + "="*60)
    print("DISEASE SEVERITY ANALYSIS")
    print("="*60)
    severity = analytics.disease_severity_analysis()
    print(severity['by_disease'])
    
    print("\n" + "="*60)
    print("INTERVENTION EFFECTIVENESS")
    print("="*60)
    eff = analytics.intervention_effectiveness()
    print(eff)
    
    print("\n" + "="*60)
    print("ROI ANALYSIS")
    print("="*60)
    roi = analytics.roi_analysis()
    for k, v in roi.items():
        print(f"{k}: {v}")
    
    print("\n" + "="*60)
    print("REGIONAL INSIGHTS - Eastern")
    print("="*60)
    regional = analytics.regional_insights('Eastern')
    for k, v in regional.items():
        print(f"{k}: {v}")
    
    print("\n" + "="*60)
    print("RISK ASSESSMENT")
    print("="*60)
    risk = analytics.risk_assessment()
    for k, v in risk.items():
        print(f"{k}: {v}")
