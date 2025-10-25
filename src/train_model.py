
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
import joblib, os

def train_yield_model(df, model_path='../models/yield_model.joblib'):
    df['rain_rolling_mean'] = df.groupby('state')['annual_rainfall_mm'].transform(lambda x: x.rolling(3,1).mean())
    X = df[['annual_rainfall_mm','year','rain_rolling_mean']].fillna(method='bfill')
    y = df['crop_yield_t_per_ha']
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train,y_train)
    preds = model.predict(X_test)
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(model, model_path)
    return {'r2': r2_score(y_test,preds), 'rmse': mean_squared_error(y_test,preds,squared=False)}

if __name__=='__main__':
    from analysis_utils import merge_data
    df = merge_data('../data/rainfall_data.csv','../data/crop_yield_data.csv')
    metrics = train_yield_model(df)
    print(metrics)
