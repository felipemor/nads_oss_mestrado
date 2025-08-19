from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import pandas as pd
from sklearn.preprocessing import RobustScaler
from sklearn.pipeline import Pipeline
from pyod.models.iforest import IForest
import mlflow, joblib, os

DATA_PATH = os.getenv("DATA_PATH", "/opt/airflow/data/features_train.parquet")
MODEL_OUT = os.getenv("MODEL_OUT", "/opt/airflow/models/iforest.joblib")

def train_iforest(**context):
    X = pd.read_parquet(DATA_PATH)
    num_cols = [c for c in X.columns if c not in ['label','split','ts_window_start','ts_window_end']]
    pipe = Pipeline([("scaler", RobustScaler()),
                     ("iforest", IForest(n_estimators=400, max_samples=256, contamination=0.005, random_state=42))])
    with mlflow.start_run():
        pipe.fit(X[num_cols])
        joblib.dump(pipe, MODEL_OUT)
        mlflow.log_param("contamination", 0.005)
        mlflow.log_artifact(MODEL_OUT)

default_args = {"owner": "secops", "retries": 0}
with DAG("nads_iforest_training", start_date=datetime(2025,1,1), schedule="0 2 * * *", catchup=False, default_args=default_args) as dag:
    train = PythonOperator(task_id="train_iforest", python_callable=train_iforest)
