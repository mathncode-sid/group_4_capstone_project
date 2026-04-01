"""
Streamlit Dashboard - Farmer-facing interface for crop health and value optimization.
Run with: streamlit run dashboard.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data_loader import DataLoader
from economic_engine import EconomicEngine
from analytics import FarmAnalytics, ComparisonAnalysis


# Page configuration
st.set_page_config(
    page_title="Crop Health & Value Optimization",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .recommendation-good {
        background-color: #d4edda;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #28a745;
    }
    .recommendation-caution {
        background-color: #fff3cd;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #ffc107;
    }
    .recommendation-alert {
        background-color: #f8d7da;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #dc3545;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize data
@st.cache_resource
def load_data():
    return DataLoader()

loader = load_data()
engine = EconomicEngine()
analytics = FarmAnalytics(loader.df)

# ============================================================================
# SIDEBAR - Navigation and Filters
# ============================================================================
st.sidebar.title("🌾 Navigation")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Select View:",
    ["Dashboard Home", "Individual Farm Analysis", "Regional Insights", "Market Intelligence", "Risk Assessment", "Comparison Analysis"]
)

st.sidebar.markdown("---")
st.sidebar.title("⚙️ Filters")

selected_region = st.sidebar.multiselect(
    "Region",
    loader.df['region'].unique(),
    default=loader.df['region'].unique()[:2]
)

selected_crops = st.sidebar.multiselect(
    "Crops",
    loader.df['crop'].unique(),
    default=loader.df['crop'].unique()
)

selected_diseases = st.sidebar.multiselect(
    "Diseases",
    loader.df['disease'].unique(),
    default=loader.df['disease'].unique()[:3]
)

# Apply filters
filtered_df = loader.df[
    (loader.df['region'].isin(selected_region)) &
    (loader.df['crop'].isin(selected_crops)) &
    (loader.df['disease'].isin(selected_diseases))
]

st.sidebar.markdown("---")
st.sidebar.info(f"📊 Showing {len(filtered_df)} farms out of {len(loader.df)} total")


# ============================================================================
# PAGE: Dashboard Home
# ============================================================================
if page == "Dashboard Home":
    st.title("🌾 Crop Health & Value Optimization System")
    st.markdown("### Empowering Smallholder Farmers Through Data-Driven Decisions")
    
    st.markdown("""
    This platform helps farmers maximize income by:
    - 🔍 **Identifying** crop diseases early with severity assessment
    - 💰 **Quantifying** financial impact of disease and treatment options
    - ✅ **Recommending** whether to treat, wait, or monitor
    - 📈 **Optimizing** post-harvest handling and market timing
    - 📊 **Tracking** regional patterns and best practices
    """)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Farms in System", f"{len(filtered_df)}", 
                  delta=f"{len(filtered_df)/len(loader.df)*100:.0f}% of data")
    
    with col2:
        avg_severity = filtered_df['severity'].mean()
        st.metric("Average Disease Severity", f"{avg_severity:.1%}", 
                  delta=f"{'⚠️ High' if avg_severity > 0.6 else '✓ Manageable'}")
    
    with col3:
        avg_profit = filtered_df['profit'].mean()
        untreated_profit = filtered_df[filtered_df['intervention'] == 'none']['profit'].mean()
        delta = avg_profit - untreated_profit
        st.metric("Avg Profit (ksh)", f"{avg_profit:,.0f}", 
                  delta=f"{delta:+,.0f} with treatment")
    
    with col4:
        treatment_rate = (filtered_df['intervention'] != 'none').sum() / len(filtered_df)
        st.metric("Treatment Rate", f"{treatment_rate:.0%}", 
                  delta=f"{(filtered_df['intervention'] != 'none').sum()} farms")
    
    # Generate recommendations
    st.markdown("### 📋 Treatment Recommendations")
    recommendations_df = engine.batch_recommendations(filtered_df)
    summary = analytics.get_recommendations_summary(recommendations_df)
    
    rec_col1, rec_col2, rec_col3 = st.columns(3)
    
    with rec_col1:
        st.markdown(f"""
        <div class="recommendation-good">
        <h3>✅ TREAT</h3>
        <p style="font-size: 24px; font-weight: bold;">{summary['treat_count']}</p>
        <p>High ROI cases - economically justified treatment</p>
        </div>
        """, unsafe_allow_html=True)
    
    with rec_col2:
        st.markdown(f"""
        <div class="recommendation-caution">
        <h3>⏳ WAIT</h3>
        <p style="font-size: 24px; font-weight: bold;">{summary['wait_count']}</p>
        <p>Marginal ROI - monitor before deciding</p>
        </div>
        """, unsafe_allow_html=True)
    
    with rec_col3:
        st.markdown(f"""
        <div class="recommendation-alert">
        <h3>📍 MONITOR</h3>
        <p style="font-size: 24px; font-weight: bold;">{summary['monitor_count']}</p>
        <p>No treatment option or other situation</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Key visualizations
    st.markdown("### 📊 Key Metrics")
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        # Disease prevalence
        disease_counts = filtered_df['disease'].value_counts()
        fig = px.bar(
            x=disease_counts.index,
            y=disease_counts.values,
            labels={'x': 'Disease', 'y': 'Number of Farms'},
            title="Disease Prevalence",
            color=disease_counts.values,
            color_continuous_scale="Reds"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with chart_col2:
        # Profit by recommendation
        profit_by_rec = recommendations_df.groupby('action')['profit_impact'].mean()
        fig = px.bar(
            x=profit_by_rec.index,
            y=profit_by_rec.values,
            labels={'x': 'Recommendation', 'y': 'Avg Profit Impact (ksh)'},
            title="Average Profit Impact by Recommendation",
            color=['#28a745', '#ffc107', '#6c757d'],
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Crop analysis
    col3, col4 = st.columns(2)
    
    with col3:
        crop_revenue = filtered_df.groupby('crop')['revenue'].mean()
        fig = px.pie(
            values=crop_revenue.values,
            names=crop_revenue.index,
            title="Average Revenue by Crop"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col4:
        region_profit = filtered_df.groupby('region')['profit'].mean()
        fig = px.bar(
            x=region_profit.index,
            y=region_profit.values,
            labels={'x': 'Region', 'y': 'Avg Profit (ksh)'},
            title="Profitability by Region",
            color=region_profit.values,
            color_continuous_scale="Viridis"
        )
        st.plotly_chart(fig, use_container_width=True)


# ============================================================================
# PAGE: Individual Farm Analysis
# ============================================================================
elif page == "Individual Farm Analysis":
    st.title("🔍 Individual Farm Analysis")
    
    # Farm selector
    farm_ids = sorted(filtered_df['farm_id'].unique())
    selected_farm_id = st.selectbox("Select Farm", farm_ids)
    
    farm_data = loader.get_farm_by_id(selected_farm_id)
    
    if farm_data is not None:
        farm_data_dict = farm_data.to_dict()
        
        # Farm basic info
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Region", farm_data['region'])
        with col2:
            st.metric("Crop", farm_data['crop'])
        with col3:
            st.metric("Acreage", f"{farm_data['acreage']:.2f} acres")
        with col4:
            st.metric("Current Profit", f"ksh {farm_data['profit']:,.0f}")
        
        # Disease info
        st.markdown("### 🦠 Disease Information")
        
        col_disease1, col_disease2, col_disease3 = st.columns(3)
        
        with col_disease1:
            st.metric("Disease", farm_data['disease'])
        with col_disease2:
            severity_pct = farm_data['severity'] * 100
            st.metric("Severity", f"{severity_pct:.0f}%")
        with col_disease3:
            risk_level = "HIGH" if farm_data['severity'] > 0.7 else "MEDIUM" if farm_data['severity'] > 0.4 else "LOW"
            st.metric("Risk Level", risk_level)
        
        # Treatment Recommendation
        st.markdown("### ✅ Treatment Recommendation")
        
        recommendation = engine.recommend_treatment(farm_data_dict)
        
        if recommendation.action == "TREAT":
            color = "green"
            emoji = "✅"
        elif recommendation.action == "WAIT":
            color = "orange"
            emoji = "⏳"
        else:
            color = "gray"
            emoji = "📍"
        
        st.markdown(f"""
        <div style="background-color: {'#d4edda' if color == 'green' else '#fff3cd' if color == 'orange' else '#f0f0f0'}; 
                    padding: 20px; border-radius: 8px; border-left: 4px solid {color};">
        <h2>{emoji} {recommendation.action}</h2>
        <p style="font-size: 16px; line-height: 1.6;">{recommendation.reasoning}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Financial Analysis
        st.markdown("### 💰 Financial Analysis")
        
        fin_col1, fin_col2, fin_col3, fin_col4 = st.columns(4)
        
        with fin_col1:
            st.metric("Treatment Cost", f"ksh {recommendation.cost_of_treatment:,.0f}")
        with fin_col2:
            st.metric("Expected Yield Gain", f"{recommendation.yield_improvement:.2f} kg/acre")
        with fin_col3:
            st.metric("Profit Impact", f"ksh {recommendation.profit_impact:+,.0f}",
                     delta_color="off")
        with fin_col4:
            st.metric("ROI", f"{recommendation.roi_percentage:.1f}%")
        
        # Confidence and Risk
        col_conf1, col_conf2 = st.columns(2)
        
        with col_conf1:
            st.metric("Confidence Level", f"{recommendation.confidence:.0%}")
        with col_conf2:
            st.metric("Risk Level", recommendation.risk_level)
        
        # Yield comparison
        st.markdown("### 📈 Yield & Revenue Impact")
        
        yield_chart_col, revenue_chart_col = st.columns(2)
        
        with yield_chart_col:
            yield_data = pd.DataFrame({
                'Scenario': ['Without Treatment', 'With Treatment'],
                'Yield (kg/acre)': [farm_data['yield_no_treatment'], farm_data['yield_with_treatment']]
            })
            fig = px.bar(yield_data, x='Scenario', y='Yield (kg/acre)',
                        color=['#e74c3c', '#27ae60'], title="Yield Comparison")
            st.plotly_chart(fig, use_container_width=True)
        
        with revenue_chart_col:
            revenue_no_treat = farm_data['yield_no_treatment'] * farm_data['price_now']
            revenue_treat = farm_data['yield_with_treatment'] * farm_data['price_now']
            revenue_net = revenue_treat - farm_data['cost']
            
            revenue_data = pd.DataFrame({
                'Scenario': ['Without Treatment', 'With Treatment\n(Revenue)', 'With Treatment\n(Profit)'],
                'Amount (ksh)': [revenue_no_treat, revenue_treat, revenue_net]
            })
            fig = px.bar(revenue_data, x='Scenario', y='Amount (ksh)',
                        color=['#3498db', '#2ecc71', '#f39c12'], title="Revenue Comparison")
            st.plotly_chart(fig, use_container_width=True)
        
        # Price scenario analysis
        st.markdown("### 🎲 Price Scenario Analysis")
        
        scenarios = engine.simulate_scenarios(farm_data_dict)
        
        fig = px.line(scenarios, x='price_multiplier', y='profit_impact',
                     markers=True, 
                     title="Profit Impact Under Different Price Scenarios",
                     labels={'price_multiplier': 'Price Multiplier', 'profit_impact': 'Profit Impact (ksh)'})
        st.plotly_chart(fig, use_container_width=True)
        
        # Post-harvest analysis
        st.markdown("### 🏭 Post-Harvest Management")
        
        ph_col1, ph_col2, ph_col3 = st.columns(3)
        
        with ph_col1:
            st.metric("Storage Days", f"{farm_data['storage_days']} days")
        with ph_col2:
            st.metric("Post-Harvest Loss", f"{farm_data['post_harvest_loss_pct']:.1%}")
        with ph_col3:
            loss_amount = farm_data['yield_with_treatment'] * farm_data['post_harvest_loss_pct']
            st.metric("Loss Amount", f"{loss_amount:.2f} kg/acre")
        
        # Storage recommendation
        if farm_data['storage_days'] > 20:
            st.warning("⚠️ Recommendation: Reduce storage duration to minimize post-harvest losses. Consider selling within 14-18 days.")
        elif farm_data['storage_days'] > 10:
            st.info("ℹ️ Tip: Current storage duration is moderate. Ensure proper ventilation and monitor for spoilage.")
        else:
            st.success("✓ Good: Short storage duration minimizes loss risk.")
    
    else:
        st.error("Farm data not found")


# ============================================================================
# PAGE: Regional Insights
# ============================================================================
elif page == "Regional Insights":
    st.title("📍 Regional Insights")
    
    selected_region = st.selectbox("Select Region", loader.df['region'].unique())
    
    regional_data = analytics.regional_insights(selected_region)
    
    st.markdown(f"### {selected_region} Region Analysis")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Active Farms", regional_data['farm_count'])
    with col2:
        st.metric("Avg Profit", f"ksh {regional_data['avg_profitability']:,.0f}")
    with col3:
        st.metric("Treatment Rate", f"{regional_data['treatment_rate']:.0%}")
    with col4:
        st.metric("Market Price", f"ksh {regional_data['market_price']:.0f}/kg")
    
    # Crops
    st.markdown("### 🌱 Popular Crops")
    crops_data = pd.DataFrame(list(regional_data['popular_crops'].items()), 
                             columns=['Crop', 'Count'])
    fig = px.bar(crops_data, x='Crop', y='Count', title="Crop Distribution")
    st.plotly_chart(fig, use_container_width=True)
    
    # Diseases
    st.markdown("### 🦠 Common Diseases")
    disease_data = pd.DataFrame(list(regional_data['common_diseases'].items()), 
                               columns=['Disease', 'Count'])
    fig = px.bar(disease_data, x='Disease', y='Count', color='Count',
                color_continuous_scale='Reds', title="Disease Prevalence")
    st.plotly_chart(fig, use_container_width=True)
    
    # Regional vs Others
    st.markdown("### 📊 Comparison with Other Regions")
    
    comparison_df = []
    for region_name in loader.df['region'].unique():
        regional_insights = analytics.regional_insights(region_name)
        comparison_df.append({
            'Region': region_name,
            'Avg Profit': regional_insights['avg_profitability'],
            'Treatment Rate': regional_insights['treatment_rate']
        })
    
    comparison_df = pd.DataFrame(comparison_df)
    
    fig = px.bar(comparison_df, x='Region', y='Avg Profit', 
                title="Profitability Comparison Across Regions",
                color='Avg Profit', color_continuous_scale='Viridis')
    st.plotly_chart(fig, use_container_width=True)


# ============================================================================
# PAGE: Market Intelligence
# ============================================================================
elif page == "Market Intelligence":
    st.title("📈 Market Intelligence")
    
    market_insights = analytics.market_insights()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Current Avg Price", f"ksh {market_insights['avg_current_price']:.0f}/kg")
    with col2:
        st.metric("Expected Future Price", f"ksh {market_insights['avg_future_price']:.0f}/kg")
    with col3:
        expected_change = market_insights['predicted_price_change_pct']
        st.metric("Expected Price Change", f"{expected_change:+.1f}%")
    
    st.markdown("---")
    
    # Price by crop
    st.markdown("### Price Analysis by Crop")
    
    crop_prices = []
    for crop in loader.df['crop'].unique():
        crop_data = loader.df[loader.df['crop'] == crop]
        crop_prices.append({
            'Crop': crop,
            'Current Price': crop_data['price_now'].mean(),
            'Future Price': crop_data['price_future'].mean(),
            'Expected Change %': (crop_data['price_future'].mean() - crop_data['price_now'].mean()) / crop_data['price_now'].mean() * 100
        })
    
    crop_price_df = pd.DataFrame(crop_prices)
    
    fig = px.bar(crop_price_df, x='Crop', y=['Current Price', 'Future Price'],
                title="Price Comparison by Crop",
                barmode='group')
    st.plotly_chart(fig, use_container_width=True)
    
    # Price by region
    st.markdown("### Price Analysis by Region")
    
    region_prices = []
    for region in loader.df['region'].unique():
        region_data = loader.df[loader.df['region'] == region]
        region_prices.append({
            'Region': region,
            'Current Price': region_data['price_now'].mean(),
            'Future Price': region_data['price_future'].mean(),
            'Expected Change %': (region_data['price_future'].mean() - region_data['price_now'].mean()) / region_data['price_now'].mean() * 100
        })
    
    region_price_df = pd.DataFrame(region_prices)
    
    fig = px.bar(region_price_df, x='Region', y=['Current Price', 'Future Price'],
                title="Price Comparison by Region",
                barmode='group')
    st.plotly_chart(fig, use_container_width=True)
    
    # Timing recommendation
    st.markdown("### ⏰ Sell Timing Recommendation")
    
    if market_insights['predicted_price_change_pct'] > 5:
        st.success("📈 Prices expected to RISE. Recommended timing: In 1-2 months after harvest and storage.")
    elif market_insights['predicted_price_change_pct'] < -5:
        st.warning("📉 Prices expected to FALL. Recommended timing: Sell quickly after harvest to capture current prices.")
    else:
        st.info("➡️ Prices expected to remain STABLE. Sell when convenient after harvest.")


# ============================================================================
# PAGE: Risk Assessment
# ============================================================================
elif page == "Risk Assessment":
    st.title("⚠️ Risk Assessment")
    
    risk_assessment = analytics.risk_assessment()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("🟢 Low Risk Farms", risk_assessment['low_risk_farms'])
    with col2:
        st.metric("🟡 Medium Risk Farms", risk_assessment['medium_risk_farms'])
    with col3:
        st.metric("🔴 High Risk Farms", risk_assessment['high_risk_farms'])
    
    # Risk distribution
    st.markdown("### Risk Distribution")
    
    risk_data = pd.DataFrame({
        'Risk Level': ['Low', 'Medium', 'High'],
        'Farms': [
            risk_assessment['low_risk_farms'],
            risk_assessment['medium_risk_farms'],
            risk_assessment['high_risk_farms']
        ]
    })
    
    fig = px.pie(risk_data, values='Farms', names='Risk Level',
                color_discrete_map={'Low': '#27ae60', 'Medium': '#f39c12', 'High': '#e74c3c'})
    st.plotly_chart(fig, use_container_width=True)
    
    # High risk details
    st.markdown("### High Risk Farms - Details")
    
    hr_col1, hr_col2 = st.columns(2)
    
    with hr_col1:
        st.metric("Total High-Risk Farms", risk_assessment['high_risk_farms'])
        st.metric("Without Treatment", risk_assessment['untreated_high_severity'])
    
    with hr_col2:
        st.metric("Avg Profit (High-Risk)", f"ksh {risk_assessment['high_risk_details']['avg_profit']:,.0f}")
    
    # High risk diseases
    st.markdown("#### Common Diseases in High-Risk Farms")
    diseases = risk_assessment['high_risk_details']['diseases']
    if diseases:
        disease_df = pd.DataFrame(list(diseases.items()), columns=['Disease', 'Count'])
        fig = px.bar(disease_df, x='Disease', y='Count', color='Count',
                    color_continuous_scale='Reds')
        st.plotly_chart(fig, use_container_width=True)
    
    # High risk by region
    st.markdown("#### High-Risk Prevalence by Region")
    regions = risk_assessment['high_risk_details']['regions']
    if regions:
        region_df = pd.DataFrame(list(regions.items()), columns=['Region', 'Count'])
        fig = px.bar(region_df, x='Region', y='Count', color='Count',
                    color_continuous_scale='Reds')
        st.plotly_chart(fig, use_container_width=True)


# ============================================================================
# PAGE: Comparison Analysis
# ============================================================================
elif page == "Comparison Analysis":
    st.title("🔄 Comparison Analysis")
    
    st.markdown("### Management Strategy Comparison")
    
    comparison_results = ComparisonAnalysis.compare_management_strategies(filtered_df)
    
    col1, col2, col3 = st.columns(3)
    
    for idx, row in comparison_results.iterrows():
        strategy = row['strategy']
        profit = row['avg_profit']
        cost = row['total_cost']
        
        if idx == 0:
            col = col1
        elif idx == 1:
            col = col2
        else:
            col = col3
        
        with col:
            st.markdown(f"""
            <div style="background-color: #f0f2f6; padding: 15px; border-radius: 8px;">
            <h4>{strategy}</h4>
            <p>Farms Treated: <b>{row['farms_treated']}</b></p>
            <p>Avg Profit: <b>ksh {profit:,.0f}</b></p>
            <p>Total Cost: <b>ksh {cost:,.0f}</b></p>
            </div>
            """, unsafe_allow_html=True)
    
    # Comparison chart
    fig = px.bar(comparison_results, x='strategy', y='avg_profit',
                color=['#27ae60', '#f39c12', '#3498db'],
                title="Profit Comparison by Strategy",
                labels={'strategy': 'Strategy', 'avg_profit': 'Average Profit (ksh)'})
    st.plotly_chart(fig, use_container_width=True)
    
    # Cost analysis
    st.markdown("### Cost-Benefit Analysis")
    
    cost_col1, cost_col2 = st.columns(2)
    
    with cost_col1:
        total_cost = filtered_df[filtered_df['intervention'] != 'none']['cost'].sum()
        total_profit = filtered_df[filtered_df['intervention'] != 'none']['profit'].sum()
        
        st.metric("Total Treatment Cost", f"ksh {total_cost:,.0f}")
        st.metric("Total Profit (Treated Farms)", f"ksh {total_profit:,.0f}")
    
    with cost_col2:
        untreated_profit = filtered_df[filtered_df['intervention'] == 'none']['profit'].sum()
        roi = ((total_profit - total_cost) - untreated_profit) / (total_cost if total_cost > 0 else 1) * 100
        
        st.metric("ROI of Treating High-Risk Farms", f"{roi:.0f}%")


# ============================================================================
# Footer
# ============================================================================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
<p><strong>Crop Health & Value Optimization System</strong></p>
<p>Empowering smallholder farmers in Kenya through data-driven decision support</p>
<p style="font-size: 12px;">Data: {count} farms | Last Updated: April 2026</p>
</div>
""".format(count=len(loader.df)), unsafe_allow_html=True)
