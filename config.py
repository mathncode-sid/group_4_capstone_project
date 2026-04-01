"""
Configuration and Parameters for the MVP System
Adjust these values to customize system behavior
"""

# ============================================================================
# ECONOMIC ENGINE CONFIGURATION
# ============================================================================

class EconomicConfig:
    """Economic decision engine parameters."""
    
    # Treatment Recommendation Thresholds
    MIN_ROI_THRESHOLD = 0.20  # Minimum ROI (20%) to recommend treatment
                              # Increase to be more conservative
                              # Decrease to treat more aggressively
    
    SEVERITY_RISK_THRESHOLD = 0.70  # Severity level (70%) that's considered "high risk"
                                    # Even low ROI treatments recommended if severity exceeds this
    
    EFFECTIVENESS_MIN = 0.50  # Minimum treatment effectiveness (50%) to recommend
    
    # Action Definitions
    ACTIONS = {
        "TREAT": "Economically justified - proceed with treatment",
        "WAIT": "Marginal ROI - monitor disease before deciding",
        "MONITOR": "No clear action - observe for changes",
    }
    
    # Risk Levels
    RISK_LEVELS = {
        "LOW": {"min": 0.0, "max": 0.4, "yield_loss_threshold": 0},
        "MEDIUM": {"min": 0.4, "max": 0.7, "yield_loss_threshold": -500},
        "HIGH": {"min": 0.7, "max": 1.0, "yield_loss_threshold": None},
    }


# ============================================================================
# ANALYTICS CONFIGURATION
# ============================================================================

class AnalyticsConfig:
    """Analytics and insights parameters."""
    
    # Post-Harvest Loss Analysis
    OPTIMAL_STORAGE_DAYS_MIN = 3
    OPTIMAL_STORAGE_DAYS_MAX = 14
    ACCEPTABLE_LOSS_RATE = 0.25  # 25% acceptable post-harvest loss
    
    # Market Analysis
    PRICE_VOLATILITY_THRESHOLD = 15.0  # 15% price standard deviation = volatile
    SIGNIFICANT_PRICE_CHANGE = 0.05  # 5% price change is significant
    
    # Disease Analysis
    HIGH_PREVALENCE_THRESHOLD = 0.2  # Disease affecting 20%+ of farms is widespread
    SEVERITY_BY_DISEASE_THRESHOLD = 0.6  # Average severity 60%+ = serious concern


# ============================================================================
# DASHBOARD CONFIGURATION
# ============================================================================

class DashboardConfig:
    """Dashboard display and interaction parameters."""
    
    # UI Configuration
    PAGE_TITLE = "Crop Health & Value Optimization System"
    PAGE_ICON = "🌾"
    LAYOUT = "wide"
    
    # Filters
    DEFAULT_REGIONS = None  # None = all regions
    DEFAULT_CROPS = None  # None = all crops
    DEFAULT_DISEASES = None  # None = all diseases
    
    # Colors
    COLORS = {
        "TREAT": "#28a745",      # Green
        "WAIT": "#ffc107",       # Yellow
        "MONITOR": "#6c757d",    # Gray
        "HIGH_RISK": "#dc3545",  # Red
        "MEDIUM_RISK": "#fd7e14", # Orange
        "LOW_RISK": "#28a745",   # Green
    }
    
    # Chart Configuration
    CHART_HEIGHT = 400
    CHART_TEMPLATE = "plotly_white"
    
    # Number Formatting
    CURRENCY_FORMAT = "ksh {:,.0f}"
    PERCENTAGE_FORMAT = "{:.1%}"
    DECIMAL_FORMAT = "{:.2f}"


# ============================================================================
# DATA CONFIGURATION
# ============================================================================

class DataConfig:
    """Data loading and preprocessing parameters."""
    
    # File Configuration
    DATA_FILE = "full_synthetic_agri_system.csv"
    CACHE_TIME = 3600  # Cache data for 1 hour
    
    # Data Validation
    REQUIRED_COLUMNS = [
        'farm_id', 'region', 'crop', 'acreage',
        'temperature', 'humidity', 'disease', 'severity',
        'intervention', 'cost', 'effectiveness',
        'yield_no_treatment', 'yield_with_treatment',
        'storage_days', 'post_harvest_loss_pct',
        'price_now', 'price_future', 'revenue', 'profit'
    ]
    
    # Data Ranges (for validation)
    RANGES = {
        'severity': (0, 1),
        'effectiveness': (0, 1),
        'post_harvest_loss_pct': (0, 1),
        'acreage': (0.1, 10),
        'storage_days': (1, 90),
        'temperature': (10, 35),
        'humidity': (0, 100),
    }


# ============================================================================
# RECOMMENDATION LOGIC CUSTOMIZATION
# ============================================================================

class RecommendationLogic:
    """Customize recommendation decision logic."""
    
    # Sentiment Scores (higher = more likely to treat)
    @staticmethod
    def calculate_recommendation_score(severity, roi, effectiveness, yield_loss):
        """
        Calculate composite score for treatment recommendation.
        
        Args:
            severity: Disease severity (0-1)
            roi: Return on investment (0-1+ as decimal)
            effectiveness: Treatment effectiveness (0-1)
            yield_loss: Yield loss without treatment (kg/acre)
        
        Returns:
            score: 0-100 score (higher = more likely to TREAT)
        """
        score = 0
        
        # Severity contributes 30 points max
        score += severity * 30
        
        # ROI contributes 40 points max
        score += min(roi / 1.0, 1.0) * 40  # Cap at ROI=100%
        
        # Effectiveness contributes 20 points max
        score += effectiveness * 20
        
        # Yield loss contributes 10 points max
        # More yield loss = higher treatment priority
        score += min(yield_loss / 2000, 1.0) * 10
        
        return min(score, 100)
    
    @staticmethod
    def get_recommendation(score):
        """Get recommendation based on composite score."""
        if score >= 60:
            return "TREAT"
        elif score >= 30:
            return "WAIT"
        else:
            return "MONITOR"


# ============================================================================
# FINANCIAL PARAMETERS
# ============================================================================

class FinancialConfig:
    """Financial calculation parameters."""
    
    # Currency
    CURRENCY = "KSH"
    
    # Inflation/Time Adjustment
    DISCOUNT_RATE = 0.05  # 5% discount rate for future values
    INFLATION_RATE = 0.08  # 8% annual inflation
    
    # Cost Categories
    COST_MULTIPLIER_CHEMICAL = 1.0  # Baseline
    COST_MULTIPLIER_BIOLOGICAL = 0.95  # Slightly cheaper
    COST_MULTIPLIER_NONE = 0.0  # No cost
    
    # Price Sensitivity
    PRICE_ELASTICITY = 0.8  # 0.8 = inelastic (10% price change → 8% qty change)


# ============================================================================
# REPORTING CONFIGURATION
# ============================================================================

class ReportingConfig:
    """Report generation parameters."""
    
    # Report Types
    FARM_REPORT = "farm"
    REGIONAL_REPORT = "regional"
    MARKET_REPORT = "market"
    RISK_REPORT = "risk"
    
    # Export Formats
    FORMAT_CSV = "csv"
    FORMAT_PDF = "pdf"
    FORMAT_EXCEL = "xlsx"
    FORMAT_JSON = "json"
    
    # Precision
    DECIMAL_PLACES = 2
    PERCENTAGE_DECIMAL_PLACES = 1


# ============================================================================
# ALERTING CONFIGURATION
# ============================================================================

class AlertingConfig:
    """Alert thresholds and notifications."""
    
    # Critical Thresholds
    CRITICAL_SEVERITY = 0.85  # Alert if severity > 85%
    CRITICAL_LOSS_RATE = 0.50  # Alert if loss > 50%
    CRITICAL_PROFIT_RISK = -1000  # Alert if profit risk < -1000 KSH
    
    # Alert Channels (for future implementation)
    ALERT_CHANNELS = ["dashboard", "email", "sms"]  # To be implemented
    
    # Alert Priority
    PRIORITY_CRITICAL = 1
    PRIORITY_HIGH = 2
    PRIORITY_MEDIUM = 3
    PRIORITY_LOW = 4


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

"""
EXAMPLE 1: More Conservative Recommendations
    Goal: Only treat when ROI is very high
    
    # In economic_engine.py, modify:
    MIN_ROI_THRESHOLD = 0.50  # Changed from 0.20
    SEVERITY_RISK_THRESHOLD = 0.85  # Changed from 0.70
    
EXAMPLE 2: Region-Specific Parameters
    Goal: Different thresholds for different regions
    
    # In economic_engine.py:
    if region == "Central":
        MIN_ROI_THRESHOLD = 0.15  # More lenient
    elif region == "Western":
        MIN_ROI_THRESHOLD = 0.25  # Standard
    else:
        MIN_ROI_THRESHOLD = 0.35  # More conservative
    
EXAMPLE 3: Disease-Specific Recommendations
    Goal: Different logic for different diseases
    
    # In economic_engine.py recommend_treatment():
    if disease == "late_blight":
        SEVERITY_RISK_THRESHOLD = 0.50  # More aggressive
    elif disease == "rust":
        SEVERITY_RISK_THRESHOLD = 0.75  # Less aggressive
    
EXAMPLE 4: Season-Based Adjustments
    Goal: Adjust recommendations based on season
    
    # In economic_engine.py:
    if is_rainy_season():
        SEVERITY_RISK_THRESHOLD = 0.60  # Higher risk
    else:
        SEVERITY_RISK_THRESHOLD = 0.75  # Lower risk
    
EXAMPLE 5: Crop-Specific Margins
    Goal: Require different ROI for different crops
    
    # In economic_engine.py:
    CROP_ROI_THRESHOLDS = {
        "maize": 0.15,      # Lower margin crop
        "tomato": 0.25,     # Medium margin crop
        "beans": 0.35,      # Higher margin crop
    }
"""

# ============================================================================
# SYSTEM HEALTH CHECKS
# ============================================================================

def validate_configuration():
    """Validate that all configuration values are sensible."""
    
    checks = []
    
    # Economic thresholds
    if not (0 <= EconomicConfig.MIN_ROI_THRESHOLD <= 1):
        checks.append("MIN_ROI_THRESHOLD must be between 0 and 1")
    
    if not (0 <= EconomicConfig.SEVERITY_RISK_THRESHOLD <= 1):
        checks.append("SEVERITY_RISK_THRESHOLD must be between 0 and 1")
    
    # Analytics ranges
    for col, (min_val, max_val) in DataConfig.RANGES.items():
        if min_val >= max_val:
            checks.append(f"Invalid range for {col}: min >= max")
    
    # Alert thresholds
    if AlertingConfig.CRITICAL_SEVERITY > 1:
        checks.append("CRITICAL_SEVERITY cannot exceed 1")
    
    return checks


# ============================================================================
# QUICK REFERENCE
# ============================================================================

"""
KEY PARAMETERS TO ADJUST:

1. Treatment Conservatism
   - Increase MIN_ROI_THRESHOLD → treat fewer farms (more conservative)
   - Decrease MIN_ROI_THRESHOLD → treat more farms (more aggressive)
   
2. Risk Sensitivity
   - Increase SEVERITY_RISK_THRESHOLD → ignore high-severity cases more
   - Decrease SEVERITY_RISK_THRESHOLD → flag more farms as high-risk
   
3. Effectiveness Requirements
   - Increase EFFECTIVENESS_MIN → only treat if very effective
   - Decrease EFFECTIVENESS_MIN → treat even marginally effective options
   
4. Post-Harvest Focus
   - Decrease OPTIMAL_STORAGE_DAYS_MAX → recommend faster sales
   - Increase ACCEPTABLE_LOSS_RATE → tolerante higher losses
   
5. Market Sensitivity
   - Decrease SIGNIFICANT_PRICE_CHANGE → respond to smaller price shifts
   - Adjust PRICE_VOLATILITY_THRESHOLD → change risk definition

Default values are calibrated for Kenyan smallholder farms.
Adjust based on your specific context and validation results.
"""

if __name__ == "__main__":
    print("Configuration Module Loaded")
    print("\nValidation Results:")
    checks = validate_configuration()
    if checks:
        for check in checks:
            print(f"  ⚠️  {check}")
    else:
        print("  ✓ All configuration parameters are valid")
