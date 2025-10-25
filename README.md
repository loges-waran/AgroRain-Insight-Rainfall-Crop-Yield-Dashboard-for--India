
# 🌾 AgroRain Insight: Rainfall & Crop Yield Dashboard

An interactive Streamlit web app analyzing the relationship between rainfall and crop yield across Indian states. Includes simulated live data generation and a machine learning model for yield prediction.

## 🚀 Features
- Interactive dashboard with rainfall and yield trends
- State-wise correlation visualization
- Machine learning model for predicting yield
- Simulated “live” rainfall data generation

## 🧠 Run Instructions
```bash
pip install -r requirements.txt
streamlit run src/app.py
```

## 📊 Data
The data in `data/` is simulated to resemble realistic rainfall and yield patterns. You can later connect `src/generate_live_data.py` to real IMD or Open-Meteo APIs.

## 📁 Project Structure
```
AgroRain-Insight/
├── data/
├── src/
├── models/
├── README.md
└── requirements.txt
```
