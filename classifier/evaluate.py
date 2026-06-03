import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay
import numpy as np
import os
import matplotlib.pyplot as plt

IMG_SIZE = 299
BATCH_SIZE = 16
DATA_DIR = "data/processed"

# Load model
model = tf.keras.models.load_model("classifier/inception_rp.h5")

# Test data generator
test_gen = ImageDataGenerator(rescale=1./255)

test_data = test_gen.flow_from_directory(
    os.path.join(DATA_DIR, "test"),
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="binary",
    shuffle=False
)

# Predictions
preds = model.predict(test_data)
y_pred = (preds > 0.5).astype(int).ravel()
y_true = test_data.classes

# ---- TEXT METRICS (KEEP THIS) ----
print(classification_report(y_true, y_pred))
print("Confusion Matrix:")
cm = confusion_matrix(y_true, y_pred)
print(cm)

# ---- SAVE CONFUSION MATRIX IMAGE (NEW) ----
os.makedirs("metrics", exist_ok=True)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Normal", "RP"]
)

disp.plot(cmap="Blues")
plt.title("Confusion Matrix - RP Classification")

plt.savefig("metrics/confusion_matrix.png")
plt.close()

print("✅ Confusion matrix image saved at backend/metrics/confusion_matrix.png")

