
import pandas as pd

def merge_data(rain_path, yield_path):
    df_rain = pd.read_csv(rain_path)
    df_yield = pd.read_csv(yield_path)
    df = pd.merge(df_rain, df_yield, on=['state','year'], how='inner')
    return df

def compute_correlation(df):
    return df.groupby('state')[['annual_rainfall_mm','crop_yield_t_per_ha']].corr().iloc[0::2,-1].reset_index().drop(columns=['level_1']).rename(columns={'crop_yield_t_per_ha':'correlation'})
