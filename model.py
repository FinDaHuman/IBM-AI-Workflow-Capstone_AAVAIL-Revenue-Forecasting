import time
import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split
from logger import update_train_log, update_predict_log
from cslib import fetch_data, feature_engineer

MODEL_DIR = os.path.join(os.path.dirname(__file__), "models")
if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

MODEL_VERSION = "0.1"

def model_train(data_dir, test=False):
    """
    Train the model.
    """
    start_time = time.time()
    
    # fetch and engineer data
    df = fetch_data(data_dir)
    df = feature_engineer(df)
    
    # train model
    # (Mock implementation)
    X = df[['year', 'month']]
    y = df['revenue']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestRegressor(n_estimators=10, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    rmse = mean_squared_error(y_test, y_pred, squared=False)
    
    # save model
    model_name = "sl-model-test.joblib" if test else f"sl-model-{MODEL_VERSION}.joblib"
    joblib.dump(model, os.path.join(MODEL_DIR, model_name))
    
    m, s = divmod(time.time() - start_time, 60)
    h, m = divmod(m, 60)
    runtime = "%03d:%02d:%02d" % (h, m, s)
    
    dates = (df['date'].min(), df['date'].max())
    update_train_log("RF", dates, rmse, runtime, MODEL_VERSION, test=test)
    
    return True

def model_predict(country, year, month, test=False):
    """
    Predict using the trained model.
    """
    start_time = time.time()
    
    model_name = "sl-model-test.joblib" if test else f"sl-model-{MODEL_VERSION}.joblib"
    model_path = os.path.join(MODEL_DIR, model_name)
    
    if not os.path.exists(model_path):
        raise Exception(f"Model {model_path} not found. Please train first.")
        
    model = joblib.load(model_path)
    
    # construct input
    X = pd.DataFrame({'year': [year], 'month': [month]})
    
    y_pred = model.predict(X)[0]
    
    m, s = divmod(time.time() - start_time, 60)
    h, m = divmod(m, 60)
    runtime = "%03d:%02d:%02d" % (h, m, s)
    
    update_predict_log(country, y_pred, None, f"{year}-{month}", runtime, MODEL_VERSION, test=test)
    
    return {'y_pred': y_pred}
