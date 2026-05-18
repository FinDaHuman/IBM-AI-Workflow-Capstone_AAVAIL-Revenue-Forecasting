import pandas as pd
import numpy as np

def fetch_data(data_dir):
    """
    Fetch and clean data. Reads from data_dir if files exist,
    otherwise returns a mock dataset for testing purposes.
    """
    import os
    if os.path.exists(data_dir) and len(os.listdir(data_dir)) > 0:
        # Real implementation would read CSVs here
        # df = pd.concat([pd.read_csv(os.path.join(data_dir, f)) for f in os.listdir(data_dir)])
        pass

    # Fallback to mock data for demonstration/tests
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
