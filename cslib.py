import pandas as pd
import numpy as np

def fetch_data(data_dir):
    """
    Mock function to fetch and clean data.
    In a real scenario, this reads CSV/JSON from data_dir.
    """
    df = pd.DataFrame({
        'country': ['united_kingdom', 'eire', 'germany', 'france', 'all'] * 100,
        'revenue': np.random.uniform(1000, 50000, 500),
        'date': pd.date_range(start='1/1/2023', periods=500)
    })
    return df

def feature_engineer(df):
    """
    Mock function to engineer features.
    """
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    return df
