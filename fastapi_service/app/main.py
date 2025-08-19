from fastapi import FastAPI
from pydantic import BaseModel
import os, joblib
import numpy as np
from typing import List, Dict, Any

MODEL_PATH = os.getenv("MODEL_PATH", "/app/model.joblib")

app = FastAPI(title="NADS Inference Service (OSS)")

class FeatureVector(BaseModel):
    # Exemplo mínimo — ajuste ao seu esquema real
    bytes_sum: float
    packets_sum: float
    flows_count: float
    bps: float
    pps: float
    syn_count: float
    rst_ratio: float
    fin_ratio: float
    qps: float
    nxdomain_ratio: float
    dns_entropy: float
    sni_len: float
    asn_distance: float
    geo_changed: int
    is_internal: int
    hour_of_day: int
    day_of_week: int

class InferenceRequest(BaseModel):
    items: List[FeatureVector]

@app.on_event("startup")
def load_model():
    global model, scaler
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        model = None  # pipeline pode ser montado em runtime ou via MLflow
    scaler = None

@app.post("/score")
def score(payload: InferenceRequest) -> Dict[str, Any]:
    X = np.array([[
        it.bytes_sum, it.packets_sum, it.flows_count, it.bps, it.pps,
        it.syn_count, it.rst_ratio, it.fin_ratio, it.qps, it.nxdomain_ratio,
        it.dns_entropy, it.sni_len, it.asn_distance, it.geo_changed,
        it.is_internal, it.hour_of_day, it.day_of_week
    ] for it in payload.items], dtype=float)

    if model is None:
        # Placeholder: retorna z-score simples sobre bytes_sum
        scores = (X[:,0] - X[:,0].mean()) / (X[:,0].std() + 1e-6)
        return {"scores": scores.tolist(), "threshold": 3.0, "alerts": (scores>=3.0).astype(int).tolist()}

    scores = -model.score_samples(X) if hasattr(model, "score_samples") else model.decision_function(X)
    thr = float(np.quantile(scores, 0.995))
    alerts = (scores >= thr).astype(int).tolist()
    return {"scores": scores.tolist(), "threshold": thr, "alerts": alerts}
