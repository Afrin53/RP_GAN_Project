import tensorflow as tf
import os
import matplotlib.pyplot as plt
from models import build_generator, build_discriminator

IMG_SIZE = 64
BATCH_SIZE = 16
EPOCHS = 300
NOISE_DIM = 100

data_dir = "gan/data"

def load_images():
    dataset = tf.keras.preprocessing.image_dataset_from_directory(
        data_dir,
        label_mode=None,
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE
    )
    dataset = dataset.map(lambda x: (x / 127.5) - 1.0)
    return dataset

generator = build_generator()
discriminator = build_discriminator()

cross_entropy = tf.keras.losses.BinaryCrossentropy(from_logits=True)

gen_optimizer = tf.keras.optimizers.Adam(1e-4)
disc_optimizer = tf.keras.optimizers.Adam(1e-4)

@tf.function
def train_step(images):
    noise = tf.random.normal([BATCH_SIZE, NOISE_DIM])

    with tf.GradientTape() as gen_tape, tf.GradientTape() as disc_tape:
        generated_images = generator(noise, training=True)

        real_output = discriminator(images, training=True)
        fake_output = discriminator(generated_images, training=True)

        gen_loss = cross_entropy(tf.ones_like(fake_output), fake_output)
        disc_loss = (
            cross_entropy(tf.ones_like(real_output), real_output) +
            cross_entropy(tf.zeros_like(fake_output), fake_output)
        )

    gradients_gen = gen_tape.gradient(gen_loss, generator.trainable_variables)
    gradients_disc = disc_tape.gradient(disc_loss, discriminator.trainable_variables)

    gen_optimizer.apply_gradients(zip(gradients_gen, generator.trainable_variables))
    disc_optimizer.apply_gradients(zip(gradients_disc, discriminator.trainable_variables))

    return gen_loss, disc_loss


def save_samples(epoch):
    noise = tf.random.normal([9, NOISE_DIM])
    images = generator(noise, training=False)
    images = (images + 1) / 2

    plt.figure(figsize=(5,5))
    for i in range(9):
        plt.subplot(3,3,i+1)
        plt.imshow(images[i])
        plt.axis('off')

    os.makedirs("gan/samples", exist_ok=True)
    plt.savefig(f"gan/samples/epoch_{epoch}.png")
    plt.close()


dataset = load_images()

for epoch in range(EPOCHS):
    for image_batch in dataset:
        g_loss, d_loss = train_step(image_batch)

    if epoch % 20 == 0:
        save_samples(epoch)
        print(f"Epoch {epoch} | G Loss: {g_loss:.4f} | D Loss: {d_loss:.4f}")

generator.save_weights("gan/generator.h5")
print("✅ Generator weights saved!")

