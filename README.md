# 🌾 Crop Health & Value Optimization System - MVP

An AI-driven platform that combines crop health diagnostics, economic analysis, and market intelligence to help smallholder farmers in Kenya maximize income by making data-driven decisions.

## 🎯 Project Vision

Instead of farmers losing significant value after successful production due to:
- Late disease detection
- Poor intervention decisions (treating when unprofitable)
- Inadequate post-harvest handling
- Limited market intelligence

This system provides **integrated decision support** that tells farmers:
- ✅ **Should I treat this disease?** (Economic ROI analysis)
- 💰 **How much will it cost vs. save?** (Financial transparency)
- 📦 **How should I store and handle the crop?** (Post-harvest optimization)
- 📈 **When should I sell?** (Market timing)

## 📊 What's Included in This MVP

### Core Features
1. **Disease Detection & Severity Analysis** - Understanding what diseases affect each farm
2. **Economic Decision Engine** - ROI-based treatment recommendations
3. **Post-Harvest Optimization** - Storage and handling recommendations
4. **Market Intelligence** - Price trends and optimal selling timing
5. **Interactive Dashboard** - Easy-to-use farmer interface

### Data
- **50 farm records** with comprehensive agricultural data
- Multiple regions: Western, Eastern, Rift Valley, Central
- Crops: Beans, maize, tomato
- Diseases: Angular leaf spot, late blight, rust, leaf blight, early blight
- Market data: Current prices, future forecasts, pricing history

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or navigate to the project directory
cd c:\Users\ninos\group_4_capstone_project

# Create a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Dashboard

```bash
streamlit run dashboard.py
```

This will open an interactive web application at `http://localhost:8501`

### 3. Run Analytics

```bash
# Get system overview
python data_loader.py

# Get economic analysis
python economic_engine.py

# Get detailed analytics
python analytics.py
```

## 📖 How to Use

### Dashboard Pages

1. **Dashboard Home**
   - System-wide overview
   - Treatment recommendations summary
   - Key metrics and visualizations

2. **Individual Farm Analysis**
   - Select a specific farm
   - Get personalized treatment recommendation
   - See detailed financial analysis
   - Price scenario testing

3. **Regional Insights**
   - Region-specific patterns
   - Common disease clusters
   - Regional profitability comparison

4. **Market Intelligence**
   - Price trends by crop and region
   - Optimal selling timing
   - Market forecasts

5. **Risk Assessment**
   - Identify high-risk farms
   - Disease hotspots
   - Farms needing intervention

6. **Comparison Analysis**
   - Compare management strategies
   - Cost-benefit analysis
   - Return on investment calculations

### Key Metrics Explained

- **Severity**: Disease intensity from 0-100%
  - < 40%: LOW risk
  - 40-70%: MEDIUM risk
  - > 70%: HIGH risk

- **ROI (Return on Investment)**: Net profit gain from treatment divided by cost
  - Treat if ROI > 20%

- **Confidence**: How reliable the recommendation is (based on treatment effectiveness)

- **Risk Level**: Overall farm risk from disease impact

## 🔧 Technical Architecture

```
├── data_loader.py          # Data loading and preprocessing
├── economic_engine.py      # Core decision logic (ROI calculations)
├── analytics.py            # Analytical functions and insights
├── dashboard.py            # Streamlit web interface
├── requirements.txt        # Python dependencies
└── full_synthetic_agri_system.csv  # Dataset
```

### Technology Stack

- **Streamlit**: Interactive web dashboard
- **Pandas/NumPy**: Data processing
- **Plotly**: Interactive visualizations
- **Python 3.9+**: Core language

## 💡 How the Recommendation Engine Works

### Treatment Decision Logic

For each farm, the system calculates:

1. **Yield Impact**
   ```
   Yield Gain = Yield_with_treatment - Yield_without_treatment
   ```

2. **Revenue Impact**
   ```
   Revenue Gain = Yield Gain × Current Market Price
   ```

3. **Net Profit**
   ```
   Profit Impact = Revenue Gain - Treatment Cost
   ```

4. **ROI**
   ```
   ROI = (Profit Impact / Treatment Cost) × 100
   ```

5. **Recommendation**
   - **TREAT**: ROI ≥ 20% OR (High severity AND positive profit)
   - **WAIT**: Marginal ROI (0-20%) - monitor disease progression
   - **MONITOR**: No treatment option or baseline scenario

## 📊 Sample Output

When analyzing a farm, you'll see:

```
TREATMENT RECOMMENDATION
==================================================
Action: TREAT
Risk Level: MEDIUM
Confidence: 78%
ROI: 35.2%
Treatment Cost: ksh 4,755.49
Yield Improvement: 637.54 kg/acre
Profit Impact: ksh +3,718.25

Reasoning:
Strong recommendation to treat. ROI: 35%, 
Expected profit gain: ksh 3,718.25
```

## 📈 Expected Outcomes

For farmers following the MVP recommendations:

- **Average profit increase**: 15-30% for high-risk farms
- **Treatment accuracy**: > 80% of "TREAT" recommendations yield positive ROI
- **Post-harvest loss reduction**: 20-40% with optimal storage practices
- **Market timing advantage**: 5-15% better prices with optimal selling timing

## 🚧 Roadmap (Beyond MVP)

### Phase 2: Computer Vision
- [ ] Upload crop images for disease detection
- [ ] AI-powered disease classification
- [ ] Automatic severity scoring

### Phase 3: Real-time Monitoring
- [ ] IoT sensor integration
- [ ] Real-time environmental data
- [ ] Automated alerting system

### Phase 4: Market Integration
- [ ] Live market price feeds
- [ ] Regional price comparison
- [ ] Demand forecasting

### Phase 5: Mobile App
- [ ] Mobile-first design
- [ ] Offline functionality
- [ ] SMS/USSD support

## 🔒 Data Privacy

- All data is processed locally
- No personal farmer information beyond farm ID
- Recommendations are region/crop specific (privacy-preserving)

## 📝 Notes for Developers

### Key Files to Understand

1. **economic_engine.py** - Most critical
   - `recommend_treatment()` - Main recommendation logic
   - Adjust `MIN_ROI_THRESHOLD` to change recommendation sensitivity

2. **analytics.py** - Insights layer
   - Regional and crop-specific analysis
   - Risk assessment logic

3. **dashboard.py** - UI layer
   - Add new visualizations here
   - Customize layout and styling

### Common Customizations

```python
# Adjust recommendation sensitivity
EconomicEngine.MIN_ROI_THRESHOLD = 0.15  # Was 0.20

# Add new farm filter
filtered_df = loader.df[loader.df['acreage'] > 2.0]

# Custom recommendation logic
if severity > 0.8 and cost < 1000:
    return "TREAT"
```

## 📧 Support & Feedback

For questions or improvements to the MVP:
- Check the MVP_PLAN.md for design decisions
- Run test scripts to validate functionality
- Review data_loader.py for data structure

## 📄 License

This MVP is developed for the Capstone Project - Group 4

## 🙏 Acknowledgments

Built for smallholder farmers in Kenya to maximize income through better crop management and decision-making.

---

## Team
This work was made possible by the following:

1. Jane Shiku - (GitHub)[https://github.com/Gitonga1]
2. Sidney Muriuki - (GitHub)[https://github.com/mathncode-sid]
3. Asha Mulki
