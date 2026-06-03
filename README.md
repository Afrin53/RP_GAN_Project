# GAN-Based Data Augmentation and InceptionV3 Classification of Retinitis Pigmentosa

## Overview

Retinitis Pigmentosa (RP) is a rare inherited retinal disorder that causes progressive degeneration of photoreceptor cells, leading to vision impairment and eventual blindness. Due to the limited availability of RP retinal fundus images, developing robust deep learning models for diagnosis is challenging.

This project addresses the problem of data scarcity by utilizing **Generative Adversarial Networks (GANs)** to generate realistic synthetic retinal fundus images. The augmented dataset is then used to train an **InceptionV3-based deep learning classifier** for accurate RP detection. The project also integrates **Grad-CAM explainability** and an **interactive web dashboard** for visual analysis of predictions and model performance.

---

## Key Features

- GAN-based retinal image generation
- Data augmentation for rare disease datasets
- InceptionV3 transfer learning for RP classification
- FastAPI backend for prediction services
- React-based interactive dashboard
- Grad-CAM explainability visualization
- Performance evaluation using multiple metrics
- Confusion matrix and model comparison visualization

---

## System Workflow

```text
Retinal Fundus Images
          │
          ▼
   Data Preprocessing
          │
          ▼
      GAN Training
          │
          ▼
 Synthetic RP Images
          │
          ▼
 Dataset Augmentation
          │
          ▼
 InceptionV3 Training
          │
          ▼
 RP Classification
          │
          ▼
 Performance Evaluation
          │
          ▼
 Dashboard Visualization
```

---

## Technologies Used

### Programming Languages
- Python
- JavaScript

### Deep Learning & AI
- TensorFlow
- Keras
- InceptionV3
- GAN (Generative Adversarial Network)

### Computer Vision
- OpenCV
- Grad-CAM

### Backend
- FastAPI
- Uvicorn

### Frontend
- React.js
- Tailwind CSS

### Data Processing & Visualization
- NumPy
- Pandas
- Matplotlib
- Scikit-learn

---

## Project Structure

```text
RP_GAN_Project/
│
├── backend/
│   ├── main.py
│   └── metrics/
│
├── classifier/
│   ├── train_inception.py
│   ├── train_inception_baseline.py
│   └── evaluate.py
│
├── gan/
│   ├── train_gan.py
│   ├── generate_images.py
│   ├── evaluate_fid.py
│   └── models.py
│
├── explainability/
│   ├── gradcam.py
│   └── output/
│
├── dashboard/
│   ├── public/
│   ├── src/
│   └── package.json
│
├── data/
│   ├── README.md
│   └── prepare_dataset.py
│
├── screenshots/
│
├── README.md
└── .gitignore
```

---

## Dataset

The project uses retinal fundus images from two categories:

- Retinitis Pigmentosa (RP)
- Normal / Healthy Retina

> Due to dataset size and licensing restrictions, the dataset is not included in this repository.

---

## Methodology

### 1. Data Preprocessing
- Image resizing and normalization
- Dataset organization into train, validation, and test sets
- Class balancing preparation

### 2. GAN-Based Data Augmentation
- Training Generator and Discriminator networks
- Learning retinal image distribution
- Generating synthetic RP images

### 3. Dataset Augmentation
- Combining real and synthetic RP samples
- Improving dataset diversity
- Reducing overfitting risk

### 4. InceptionV3 Classification
- Transfer learning using ImageNet pre-trained weights
- Fine-tuning for retinal image classification
- Binary classification: RP vs Normal

### 5. Explainability
- Grad-CAM visualization
- Identification of important retinal regions influencing predictions

### 6. Evaluation
Performance metrics include:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

---

## Experimental Results

The GAN-augmented dataset improved classification performance by increasing the diversity of RP samples and reducing class imbalance.

| Metric | Score |
|----------|----------|
| Accuracy | 95% |
| Precision | 94% |
| Recall | 96% |
| F1-Score | 95% |

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/Afrin53/RP_GAN_Project.git
cd RP_GAN_Project
```

### Install Python Dependencies

```bash
pip install tensorflow keras numpy pandas matplotlib scikit-learn opencv-python fastapi uvicorn pillow
```

### Install Frontend Dependencies

```bash
cd dashboard
npm install
cd ..
```

---

## Running the Application

### Start Backend Server

From the project root directory:

```bash
uvicorn backend.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

### Start Frontend Dashboard

Open a new terminal:

```bash
cd dashboard
npm start
```

Frontend Dashboard:

```text
http://localhost:3000
```

---

## Model Training

### Train GAN

```bash
python gan/train_gan.py
```

### Generate Synthetic Images

```bash
python gan/generate_images.py
```

### Train InceptionV3 Classifier

```bash
python classifier/train_inception.py
```

### Evaluate Performance

```bash
python classifier/evaluate.py
```

---

## Dashboard Capabilities

- Retinitis Pigmentosa Prediction
- Confidence Score Analysis
- Risk Assessment Visualization
- Grad-CAM Explainability
- GAN Training Visualization
- GAN Validation Results
- Confusion Matrix Display
- Model Performance Metrics
- Prediction History Tracking

---

## Applications

- Automated retinal disease screening
- AI-assisted ophthalmology
- Rare disease diagnosis
- Medical image analysis
- Clinical decision support systems

---

## Future Enhancements

- Conditional GAN (cGAN)
- StyleGAN-based retinal image generation
- Multi-class retinal disease classification
- Cloud deployment
- Real-time prediction API
- Mobile-friendly diagnostic interface

---

## Project Screenshots

### Dashboard Interface

### Dashboard Interface

![Dashboard Interface](screenshots/dashboard.png)

### GAN Training Progress

![GAN Training Progress](screenshots/gan_training.png)

### Confusion Matrix

![Confusion Matrix](screenshots/confusion_matrix.png)

---

## Author

**Afrin Mariam M**

B.Tech – Computer Science and Business Systems

Project:
**GAN-Based Data Augmentation and InceptionV3 Classification of Retinitis Pigmentosa**

---

## License

This project is developed for academic and research purposes.
