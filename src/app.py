
import streamlit as st
import pandas as pd
import plotly.express as px
from analysis_utils import merge_data, compute_correlation
import joblib, os

st.set_page_config(page_title="AgroRain Insight", layout="wide")

st.title("🌾 AgroRain Insight: Rainfall & Crop Yield Dashboard for India")

# Load data
df = merge_data('data/rainfall_data.csv','data/crop_yield_data.csv')

# Sidebar
states = sorted(df['state'].unique())
selected_state = st.sidebar.selectbox("Select State", states)
selected_years = st.sidebar.slider("Select Year Range", int(df['year'].min()), int(df['year'].max()), (2015,2025))

df_filtered = df[(df['state']==selected_state) & (df['year'].between(*selected_years))]

# Trend Chart
st.subheader(f"Rainfall vs Crop Yield Trends ({selected_state})")
fig = px.line(df_filtered, x='year', y=['annual_rainfall_mm','crop_yield_t_per_ha'],
              labels={'value':'Measurement','year':'Year','variable':'Metric'}, markers=True)
st.plotly_chart(fig, use_container_width=True)

# Correlation
corr_df = compute_correlation(df)
st.subheader("Correlation Between Rainfall & Yield by State")
fig_corr = px.bar(corr_df, x='state', y='correlation', color='correlation',
                  color_continuous_scale='RdBu', range_color=[-1,1])
st.plotly_chart(fig_corr, use_container_width=True)

# Prediction
if os.path.exists('models/yield_model.joblib'):
    model = joblib.load('models/yield_model.joblib')
    st.subheader("Yield Prediction Tool")
    rain_in = st.number_input("Enter expected annual rainfall (mm):", min_value=400.0, max_value=3000.0, value=1200.0)
    year_in = st.slider("Year:", 2015, 2025, 2025)
    rolling_mean = df_filtered['annual_rainfall_mm'].tail(3).mean()
    X_pred = pd.DataFrame([[rain_in, year_in, rolling_mean]], columns=['annual_rainfall_mm','year','rain_rolling_mean'])
    pred = model.predict(X_pred)[0]
    st.success(f"Predicted Crop Yield: {pred:.2f} tonnes/ha")
else:
    st.warning("Train the model first using train_model.py to enable predictions.")
