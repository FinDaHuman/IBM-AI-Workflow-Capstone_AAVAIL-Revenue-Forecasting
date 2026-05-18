import time
import os
import uuid
import logging

LOG_DIR = os.path.join(os.path.dirname(__file__), "logs")
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

def update_train_log(tag, dates, rmse, runtime, model_version, test=False):
    """
    update train log file
    """
    logfile = os.path.join(LOG_DIR, "train-test.log" if test else "train.log")
    
    header = ['unique_id', 'timestamp', 'tag', 'start_date', 'end_date', 'rmse', 'runtime', 'model_version']
    write_header = not os.path.exists(logfile)

    with open(logfile, 'a') as f:
        if write_header:
            f.write(",".join(header) + "\n")
        
        row = [
            str(uuid.uuid4()),
            str(time.time()),
            tag,
            str(dates[0]),
            str(dates[1]),
            str(rmse),
            str(runtime),
            model_version
        ]
        f.write(",".join(row) + "\n")

def update_predict_log(country, y_pred, y_proba, target_date, runtime, model_version, test=False):
    """
    update predict log file
    """
    logfile = os.path.join(LOG_DIR, "predict-test.log" if test else "predict.log")
    
    header = ['unique_id', 'timestamp', 'country', 'y_pred', 'y_proba', 'target_date', 'runtime', 'model_version']
    write_header = not os.path.exists(logfile)

    with open(logfile, 'a') as f:
        if write_header:
            f.write(",".join(header) + "\n")
        
        row = [
            str(uuid.uuid4()),
            str(time.time()),
            country,
            str(y_pred),
            str(y_proba),
            str(target_date),
            str(runtime),
            model_version
        ]
        f.write(",".join(row) + "\n")
