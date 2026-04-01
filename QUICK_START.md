# Quick Start Guide - MVP Testing

## Getting Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify Data
```bash
python data_loader.py
```

Expected output:
```
✓ Loaded 50 farm records
✓ Columns: 19

==================================================
DATASET SUMMARY
==================================================
Total Farms: 50
Regions: ['Western', 'Eastern', 'Rift Valley', 'Central']
...
```

### Step 3: Test Economic Engine
```bash
python economic_engine.py
```

Expected output shows a treatment recommendation with ROI and profit impact.

### Step 4: Run Analytics
```bash
python analytics.py
```

This gives you disease analysis, intervention effectiveness, ROI breakdown, etc.

### Step 5: Launch Dashboard
```bash
streamlit run dashboard.py
```

Dashboard will open at: `http://localhost:8501`

---

## Understanding the MVP Outputs

### Economic Engine Recommendation

```
Action: TREAT | WAIT | MONITOR

Metrics:
- ROI: Expected return on investment from treatment
- Confidence: How reliable is this recommendation (0-100%)
- Profit Impact: Expected change in profit (KSH)
- Risk Level: HIGH | MEDIUM | LOW
```

### Example Recommendation 1: HIGH ROI (TREAT)
```
Farm: 19 (Rift Valley, Maize)
Disease: Rust (Severity: 49%)
Action: TREAT ✅

ROI: 29.7%
Treatment Cost: 3,648 KSH
Expected Profit Gain: 18,154 KSH
Confidence: 66%

Reasoning: Strong recommendation to treat. ROI: 30%, 
Expected profit gain: 18,154 KSH.
```

### Example Recommendation 2: MARGINAL (WAIT)
```
Farm: 22 (Central, Maize)
Disease: Leaf Blight (Severity: 57%)
Action: WAIT ⏳

ROI: 15.2%
Treatment Cost: 4,264 KSH
Expected Profit Gain: 649 KSH
Confidence: 60%

Reasoning: Weak ROI (15%). Wait for more information 
or disease progression before deciding to treat.
```

### Example Recommendation 3: HIGH RISK (TREAT)
```
Farm: 26 (Rift Valley, Maize)
Disease: Leaf Blight (Severity: 95%)
Action: TREAT ✅

ROI: 1.3%
Treatment Cost: 7,104 KSH
Expected Profit Gain: 2,848 KSH
Confidence: 82%

Reasoning: Disease severity is high (95%). Recommend 
treatment to prevent further crop loss, despite marginal 
ROI (1%).
```

---

## Dashboard Navigation

### Home Dashboard
- View system overview
- See treatment recommendations summary
- Check key metrics and trends

### Individual Farm Analysis
1. Select a farm from the dropdown
2. Review disease info and severity
3. Get personalized recommendation
4. See financial projections
5. Test different price scenarios

### Regional Insights
- Compare regions' profitability
- Identify disease hotspots
- See regional patterns

### Market Intelligence
- Track price trends
- Get selling recommendations
- Compare across crops and regions

### Risk Assessment
- Identify high-risk farms
- See untreated high-severity cases
- Prioritize interventions

---

## Key Metrics Explained

### Severity (0-100%)
The intensity of the disease impact on the crop.

```
Low (< 40%)      ✓ Monitor only
Medium (40-70%)  ⚠️ Consider treatment if profitable
High (> 70%)     🔴 Likely needs treatment
```

### ROI (Return on Investment)
Ratio of profit gained vs. treatment cost.

```
ROI = (Revenue Gain - Treatment Cost) / Treatment Cost × 100

75%+ ROI  ✅ Highly profitable treatment
20-75%   ✓ Profitable, recommended
0-20%    ⏳ Marginal, monitor before treating
< 0%     ❌ Not economically viable
```

### Confidence
How reliable the recommendation is.

```
Based on: Treatment effectiveness score
> 70%   ✅ High confidence
50-70%  ✓ Moderate confidence
< 50%   ⚠️ Low confidence (few similar cases)
```

### Risk Level
Overall farm health risk.

```
LOW      0-40% severity, manageable  
MEDIUM   40-70% severity or marginal yield loss
HIGH     > 70% severity or significant yield loss
```

---

## Sample Workflows

### Workflow 1: Check If High-Risk Farm Needs Treatment

1. Go to "Risk Assessment"
2. Identify high-risk farms (red section)
3. Click farm ID → "Individual Farm Analysis"
4. Check "TREAT" recommendation
5. Review ROI and profit impact
6. Share financial data with farmer

### Workflow 2: Regional Decision Making

1. Go to "Regional Insights"
2. Select a region
3. Analyze disease prevalence
4. Compare with other regions
5. Identify most common diseases
6. Plan regional intervention campaigns

### Workflow 3: Price-Based Selling Decision

1. Go to "Market Intelligence"
2. Check price trend (rising vs. falling)
3. If rising → recommend storage 1-2 months
4. If falling → recommend immediate sale
5. Show farmer expected price impact

### Workflow 4: Compare Treatment Strategies

1. Go to "Comparison Analysis"
2. See profit impact of different strategies:
   - Treat all high-severity
   - Treat only profitable cases
   - No treatment
3. Choose strategy that maximizes farmer income

---

## Testing Checklist

- [ ] Data loads correctly (50 farms)
- [ ] Dashboard runs without errors
- [ ] Can select different farms
- [ ] Recommendations show ROI and profit impact
- [ ] Regional insights show aggregated data
- [ ] Market prices show trends
- [ ] Risk assessment identifies high-risk farms
- [ ] Filters work (region, crop, disease)
- [ ] Charts load and display correctly
- [ ] Scenario analysis runs for price variations

---

## Customization Examples

### Example 1: Make Recommendations More Conservative

```python
# In economic_engine.py
MIN_ROI_THRESHOLD = 0.35  # Only treat if ROI > 35%
```

### Example 2: Add Custom Risk Assessment

```python
# In analytics.py
def custom_risk_level(severity, yield_loss):
    if severity > 0.8 and yield_loss > 500:
        return "CRITICAL"
    elif severity > 0.6:
        return "HIGH"
    # ... etc
```

### Example 3: Filter Specific Farm Type

```python
# In dashboard.py sidebar
small_farms = loader.df[loader.df['acreage'] < 2.0]
```

---

## Performance Notes

- Dashboard loads ~50 farms instantly
- Recommendations generate in < 1 second
- Scenario analysis takes ~0.1 seconds
- Regional analytics computed on-demand

---

## Common Issues & Solutions

### Issue: Dashboard won't start
```
Solution: 
pip install --upgrade streamlit plotly pandas
```

### Issue: Data file not found
```
Solution:
Ensure full_synthetic_agri_system.csv is in the same 
directory as data_loader.py
```

### Issue: Import errors
```
Solution:
python -m pip install --upgrade -r requirements.txt
```

### Issue: Charts not displaying
```
Solution:
Browser issue - try clearing cache or using different browser
```

---

## Next Steps After MVP

1. **Collect Real Farmer Feedback**
   - Interview farmers on ease of use
   - Get feedback on recommendation accuracy
   - Identify missing features

2. **Validate Recommendations**
   - Compare predicted profit vs. actual outcomes
   - Refine ROI thresholds
   - Improve disease severity estimation

3. **Scale to More Farms**
   - Expand dataset beyond 50 farms
   - Cover more regions and seasons
   - Add more crops and disease types

4. **Add Computer Vision**
   - Integrate image-based disease detection
   - Use ML models to identify diseases automatically
   - Score severity from leaf damage

5. **Real-time Monitoring**
   - Add IoT sensor data (temperature, humidity)
   - Create automated alerts
   - Enable real-time recommendations

---

## Success Metrics for MVP

✅ **Farmers can get personalized recommendations in < 2 minutes**
✅ **80%+ of "TREAT" recommendations yield positive ROI**
✅ **Farmers understand the financial logic behind each recommendation**
✅ **System identifies all true high-risk farms (>95% recall)**
✅ **Dashboard is intuitive and requires minimal training**

---

For more details, see:
- README.md - Complete documentation
- MVP_PLAN.md - Design and planning
- Code comments in each module
