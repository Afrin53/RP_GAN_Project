import tensorflow as tf
import os
import numpy as np
import matplotlib.pyplot as plt

from models import build_generator

# ---------------- CONFIG ----------------
NOISE_DIM = 100
IMG_SIZE = 64          # MUST match GAN training
NUM_IMAGES = 500       # how many synthetic RP images to generate
BATCH_SIZE = 25
OUTPUT_DIR = "gan/generated"
# ----------------------------------------

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load generator
generator = build_generator()

# IMPORTANT: load latest trained weights
generator.load_weights("gan/generator.h5")

def generate_images():
    img_count = 0
    batch_id = 0

    while img_count < NUM_IMAGES:
        noise = tf.random.normal([BATCH_SIZE, NOISE_DIM])
        images = generator(noise, training=False)

        # Convert from [-1,1] → [0,255]
        images = (images + 1.0) / 2.0
        images = images.numpy()

        for i in range(images.shape[0]):
            if img_count >= NUM_IMAGES:
                break

            img = (images[i] * 255).astype(np.uint8)
            save_path = os.path.join(
                OUTPUT_DIR, f"rp_gan_{batch_id}_{i}.png"
            )

            plt.imsave(save_path, img)
            img_count += 1

        batch_id += 1

    print(f"✅ Generated {img_count} synthetic RP images in {OUTPUT_DIR}")

if __name__ == "__main__":
    generate_images()
