import os
import cv2
import random
import shutil
from tqdm import tqdm

# Paths
RAW_DIR = "data/raw"
PROCESSED_DIR = "data/processed"

IMG_SIZE = 299
SPLIT = {"train": 0.7, "val": 0.15, "test": 0.15}

CLASSES = {
    "RP": "RP",
    "Normal": "Normal"
}

def prepare_class(class_name):
    src_dir = os.path.join(RAW_DIR, class_name)
    images = [f for f in os.listdir(src_dir) if f.lower().endswith(('.jpg', '.png'))]
    
    random.shuffle(images)

    n_total = len(images)
    n_train = int(SPLIT["train"] * n_total)
    n_val = int(SPLIT["val"] * n_total)

    splits = {
        "train": images[:n_train],
        "val": images[n_train:n_train+n_val],
        "test": images[n_train+n_val:]
    }

    for split, split_imgs in splits.items():
        dst_dir = os.path.join(PROCESSED_DIR, split, class_name)
        os.makedirs(dst_dir, exist_ok=True)

        for img_name in tqdm(split_imgs, desc=f"{class_name} -> {split}"):
            src_path = os.path.join(src_dir, img_name)
            dst_path = os.path.join(dst_dir, img_name)

            img = cv2.imread(src_path)
            if img is None:
                continue

            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
            cv2.imwrite(dst_path, img)

if __name__ == "__main__":
    random.seed(42)
    for cls in CLASSES:
        prepare_class(cls)

    print("✅ Dataset prepared successfully!")
