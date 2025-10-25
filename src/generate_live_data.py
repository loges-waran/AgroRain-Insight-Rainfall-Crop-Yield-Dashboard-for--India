
import pandas as pd, numpy as np, datetime as dt

def simulate_live_data(states, start_year=2015, end_year=None):
    if end_year is None:
        end_year = dt.datetime.now().year
    years = list(range(start_year, end_year+1))
    np.random.seed(123)
    rows_rain, rows_yield = [], []
    for state in states:
        base_rain = np.random.uniform(700,1500)
        base_yield = np.random.uniform(2.0,4.0)
        for y in years:
            rain = base_rain + (y-start_year)*np.random.uniform(-5,5) + np.random.normal(0,100)
            yield_val = base_yield + (rain-base_rain)*0.001 + np.random.normal(0,0.25)
            rows_rain.append({'state': state, 'year': y, 'annual_rainfall_mm': round(max(rain,0),1)})
            rows_yield.append({'state': state, 'year': y, 'crop_yield_t_per_ha': round(max(yield_val,0.1),3)})
    return pd.DataFrame(rows_rain), pd.DataFrame(rows_yield)

if __name__ == "__main__":
    states = ['Punjab','Haryana','Maharashtra','Karnataka','West Bengal','Bihar','Rajasthan','Tamil Nadu','Kerala','Assam']
    df_rain, df_yield = simulate_live_data(states)
    df_rain.to_csv('../data/rainfall_data.csv', index=False)
    df_yield.to_csv('../data/crop_yield_data.csv', index=False)
    print("Simulated live data saved to data/ folder.")
