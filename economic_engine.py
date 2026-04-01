"""
Economic Decision Engine - Core logic for treatment recommendations.
Determines whether a farmer should treat a disease based on financial ROI.
"""

import pandas as pd
import numpy as np
from dataclasses import dataclass
from typing import Literal


@dataclass
class Recommendation:
    """Recommendation output structure."""
    action: Literal["TREAT", "WAIT", "MONITOR"]  # Main recommendation
    confidence: float  # 0-1 score
    roi_percentage: float  # Expected return on investment
    cost_of_treatment: float  # Treatment cost in KSH
    yield_improvement: float  # Expected yield increase (kg/acre)
    profit_impact: float  # Expected profit change (KSH)
    reasoning: str  # Explanation for farmer
    risk_level: Literal["LOW", "MEDIUM", "HIGH"]  # Risk of not treating


class EconomicEngine:
    """Core decision engine for treatment recommendations."""
    
    # Configuration parameters
    MIN_ROI_THRESHOLD = 0.20  # Treat only if ROI >= 20%
    SEVERITY_RISK_THRESHOLD = 0.7  # High severity threshold
    EFFECTIVENESS_MIN = 0.5  # Minimum effectiveness to recommend
    
    def __init__(self):
        """Initialize the economic engine."""
        pass
    
    def recommend_treatment(self, farm_data: dict) -> Recommendation:
        """
        Generate treatment recommendation for a farm.
        
        Args:
            farm_data: Dictionary with keys:
                - disease: str, disease name
                - severity: float (0-1), disease severity
                - intervention: str, intervention type (chemical, biological, none)
                - cost: float, cost of intervention in KSH
                - effectiveness: float (0-1), treatment effectiveness
                - yield_no_treatment: float, yield without treatment (kg/acre)
                - yield_with_treatment: float, yield with treatment (kg/acre)
                - price_now: float, current market price per kg
                - price_future: float, future market price per kg
                - storage_days: int, days in storage
                - post_harvest_loss_pct: float, post-harvest loss percentage
        
        Returns:
            Recommendation object with action and reasoning
        """
        
        # Extract data
        severity = farm_data.get('severity', 0.5)
        cost = farm_data.get('cost', 0)
        effectiveness = farm_data.get('effectiveness', 0)
        yield_no_treatment = farm_data.get('yield_no_treatment', 0)
        yield_with_treatment = farm_data.get('yield_with_treatment', 0)
        price_now = farm_data.get('price_now', 0)
        intervention = farm_data.get('intervention', 'none')
        
        # Special case: intervention already "none" = farmer chose not to treat
        if intervention == 'none' and cost == 0:
            return self._create_recommendation(
                action="MONITOR",
                roi=0,
                cost=0,
                yield_gain=0,
                profit_impact=0,
                confidence=0.8,
                reasoning="Current approach: No treatment applied. Monitor closely for disease progression.",
                risk="MEDIUM"
            )
        
        # Calculate yield impact
        yield_gain = yield_with_treatment - yield_no_treatment
        revenue_gain = yield_gain * price_now
        
        # Calculate net profit impact (revenue gain - treatment cost)
        profit_impact = revenue_gain - cost
        
        # Calculate ROI
        roi_percentage = (profit_impact / cost * 100) if cost > 0 else 0
        
        # Confidence based on effectiveness and data quality
        confidence = effectiveness
        
        # Determine risk level based on severity and yield loss
        risk_level = self._assess_risk_level(severity, yield_gain)
        
        # Generate recommendation
        if cost == 0:
            # No cost option (baseline)
            action = "MONITOR"
            reasoning = f"No treatment cost option available. Monitor for disease progression (severity: {severity:.1%})."
        elif profit_impact <= 0:
            # Unprofitable treatment
            action = "WAIT"
            reasoning = f"Treatment not economically viable. Cost ({cost:,.0f} KSH) exceeds expected revenue gain ({revenue_gain:,.0f} KSH)."
        elif roi_percentage >= self.MIN_ROI_THRESHOLD * 100:
            # Profitable with good ROI
            action = "TREAT"
            reasoning = f"Strong recommendation to treat. ROI: {roi_percentage:.0f}%, Expected profit gain: {profit_impact:,.0f} KSH."
        elif roi_percentage >= 0 and severity >= self.SEVERITY_RISK_THRESHOLD:
            # Marginal profit but high risk
            action = "TREAT"
            reasoning = f"Disease severity is high ({severity:.1%}). Recommend treatment to prevent further crop loss, despite marginal ROI ({roi_percentage:.0f}%)."
        else:
            # Wait and observe
            action = "WAIT"
            reasoning = f"Weak ROI ({roi_percentage:.0f}%). Wait for more information or disease progression before deciding to treat."
        
        return self._create_recommendation(
            action=action,
            roi=roi_percentage,
            cost=cost,
            yield_gain=yield_gain,
            profit_impact=profit_impact,
            confidence=confidence,
            reasoning=reasoning,
            risk=risk_level
        )
    
    def _assess_risk_level(self, severity: float, yield_gain: float) -> Literal["LOW", "MEDIUM", "HIGH"]:
        """Assess risk level based on disease severity and potential yield loss."""
        if severity >= self.SEVERITY_RISK_THRESHOLD or yield_gain < 0:
            return "HIGH"
        elif severity >= 0.5:
            return "MEDIUM"
        else:
            return "LOW"
    
    def _create_recommendation(self, action, roi, cost, yield_gain, profit_impact, 
                              confidence, reasoning, risk):
        """Helper to create Recommendation object."""
        return Recommendation(
            action=action,
            roi_percentage=roi,
            cost_of_treatment=cost,
            yield_improvement=yield_gain,
            profit_impact=profit_impact,
            confidence=confidence,
            reasoning=reasoning,
            risk_level=risk
        )
    
    def batch_recommendations(self, farms_df: pd.DataFrame) -> pd.DataFrame:
        """Generate recommendations for multiple farms."""
        recommendations = []
        
        for idx, row in farms_df.iterrows():
            farm_data = row.to_dict()
            rec = self.recommend_treatment(farm_data)
            
            recommendations.append({
                'farm_id': row.get('farm_id', idx),
                'region': row.get('region', 'Unknown'),
                'crop': row.get('crop', 'Unknown'),
                'disease': row.get('disease', 'Unknown'),
                'severity': row.get('severity', 0),
                'action': rec.action,
                'confidence': rec.confidence,
                'roi_percentage': rec.roi_percentage,
                'profit_impact': rec.profit_impact,
                'risk_level': rec.risk_level,
                'reasoning': rec.reasoning
            })
        
        return pd.DataFrame(recommendations)
    
    def simulate_scenarios(self, farm_data: dict, price_variations: list = None):
        """
        Simulate treatment recommendation under different price scenarios.
        
        Args:
            farm_data: Farm data dictionary
            price_variations: List of price multipliers to test (e.g., [0.8, 0.9, 1.0, 1.1, 1.2])
        
        Returns:
            DataFrame with scenarios
        """
        if price_variations is None:
            price_variations = [0.8, 0.9, 1.0, 1.1, 1.2]
        
        base_price = farm_data.get('price_now', 1)
        scenarios = []
        
        for multiplier in price_variations:
            scenario_data = farm_data.copy()
            scenario_data['price_now'] = base_price * multiplier
            rec = self.recommend_treatment(scenario_data)
            
            scenarios.append({
                'price_multiplier': multiplier,
                'price_per_kg': base_price * multiplier,
                'action': rec.action,
                'roi_percentage': rec.roi_percentage,
                'profit_impact': rec.profit_impact,
                'risk_level': rec.risk_level
            })
        
        return pd.DataFrame(scenarios)


# Example usage
if __name__ == "__main__":
    from data_loader import DataLoader
    
    # Load sample data
    loader = DataLoader()
    
    # Get first farm as example
    farm = loader.get_farm_by_id(0)
    farm_dict = farm.to_dict()
    
    # Generate recommendation
    engine = EconomicEngine()
    rec = engine.recommend_treatment(farm_dict)
    
    print("\n" + "="*60)
    print("TREATMENT RECOMMENDATION")
    print("="*60)
    print(f"Action: {rec.action}")
    print(f"Risk Level: {rec.risk_level}")
    print(f"Confidence: {rec.confidence:.0%}")
    print(f"ROI: {rec.roi_percentage:.1f}%")
    print(f"Treatment Cost: ksh {rec.cost_of_treatment:,.0f}")
    print(f"Yield Improvement: {rec.yield_improvement:.2f} kg/acre")
    print(f"Profit Impact: ksh {rec.profit_impact:,.0f}")
    print(f"\nReasoning:\n{rec.reasoning}")
    
    # Simulate price scenarios
    print("\n" + "="*60)
    print("PRICE SCENARIO ANALYSIS")
    print("="*60)
    scenarios = engine.simulate_scenarios(farm_dict)
    print(scenarios.to_string(index=False))
