import sys
import os
import json
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

# backend/main.py
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import tensorflow as tf
import numpy as np
import cv2
import os
from tensorflow.keras.applications.inception_v3 import preprocess_input
from explainability.gradcam import save_gradcam
from fastapi.responses import FileResponse

app = FastAPI(title="RP Detection API")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app.mount(
    "/metrics",
    StaticFiles(directory=os.path.join(BASE_DIR, "metrics")),
    name="metrics"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = "classifier/inception_rp.h5"
model = tf.keras.models.load_model(MODEL_PATH)

IMG_SIZE = 299

@app.get("/")
def root():
    return {"status": "RP Backend running"}

@app.get("/metrics")
def get_metrics():
    metrics_path = os.path.join(BASE_DIR, "metrics", "metrics.json")

    with open(metrics_path, "r") as f:
        data = json.load(f)

    return JSONResponse(content=data)


def preprocess_image(image_bytes):
    img = cv2.imdecode(np.frombuffer(image_bytes, np.uint8), cv2.IMREAD_COLOR)

    # BGR → RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Resize to Inception-V3 size
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

    # Convert to float32
    img = img.astype(np.float32)

    # Inception-V3 preprocessing
    img = preprocess_input(img)

    return np.expand_dims(img, axis=0)


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    image_bytes = file.file.read()
    img = preprocess_image(image_bytes)

    preds = model.predict(img)
    confidence = float(preds[0][0])
    confidence = max(0.0, min(confidence, 1.0))

    if confidence > 0.7:
        label = "Retinitis Pigmentosa"
        risk = "High Risk"
    elif confidence > 0.4:
        label = "Suspected RP"
        risk = "Moderate Risk"
    else:
        label = "Normal"
        risk = "Low Risk"

    return {
        "prediction": label,
        "confidence": confidence,
        "risk_level": risk
    }


@app.post("/gradcam")
def gradcam(file: UploadFile = File(...)):
    image_bytes = file.file.read()

    os.makedirs("explainability/output", exist_ok=True)
    input_path = "explainability/output/input.jpg"
    output_path = "explainability/output/gradcam_result.png"

    with open(input_path, "wb") as f:
        f.write(image_bytes)

    save_gradcam(input_path, MODEL_PATH, output_path)

    return FileResponse(output_path, media_type="image/png")
