# 👁️ Retinal OCT Disease Detection using Deep Learning

A deep learning–based system for **automatic detection of retinal diseases** from **Optical Coherence Tomography (OCT)** images.  
This project uses **transfer learning and fine-tuning** to classify retinal OCT scans into four clinically relevant categories and provides **confidence-based predictions** through an interactive **Streamlit web application**.

---

## 🔍 Problem Statement

Retinal diseases such as **CNV**, **DME**, and **AMD (Drusen)** require early and accurate diagnosis.  
Manual interpretation of OCT scans is:

- Time-consuming  
- Highly dependent on expert availability  
- Prone to inter-observer variability  

This project aims to **assist ophthalmologists** by providing a **fast, consistent, and interpretable AI-based classification system** for retinal OCT analysis.

---

## 🧠 Detectable Conditions

| Class | Disease | Description | Severity |
|------|--------|-------------|----------|
| 🔴 CNV | Choroidal Neovascularization | Abnormal blood vessel growth under the retina | High |
| 🟠 DME | Diabetic Macular Edema | Fluid accumulation in the macula | High |
| 🟡 Drusen | Early AMD indicator | Yellow retinal deposits | Medium |
| 🟢 Normal | Healthy Retina | No abnormalities | None |

---

## 🖥️ Application Interface

### 🔹 Home Screen
Upload a retinal OCT image (JPEG / PNG) to begin analysis.

![Home Screen](assets/ui_home.png)

---

### 🔹 Prediction Result
Displays the predicted disease, confidence score, and severity level.

![Prediction Result](assets/ui_prediction.png)

---

### 🔹 Probability Distribution
Shows class-wise probability distribution for transparency and interpretability.

![Probability Distribution](assets/ui_probability.png)

---

## 🏗️ Model Architecture

### 🔹 Backbone (Transfer Learning)
- **MobileNetV3Large**
- Pretrained on **ImageNet**
- Selected for:
  - High accuracy
  - Low computational cost
  - Suitability for deployment

### 🔹 Classification Head
- Global Average Pooling
- Dense (ReLU)
- Dropout (regularization)
- Softmax output layer (4 classes)

---

## 🔁 Training Pipeline

### 📌 Dataset
- Retinal OCT image dataset (Kaggle)
- Classes: CNV, DME, DRUSEN, NORMAL
- Split: Train / Validation / Test

---

### 📌 Phase 1 – Base Training
- Backbone frozen
- Optimizer: Adam
- Learning rate: 1e-3
- Loss: Categorical Crossentropy
- Metrics:
  - Accuracy
  - AUC
  - Precision
  - Recall

---

### 📌 Phase 2 – Fine-Tuning
- Last **30 layers unfrozen**
- Lower learning rate (1e-5 → 5e-6)
- Data augmentation:
  - Rotation
  - Zoom
  - Horizontal flip
  - Contrast adjustment

---

### 📌 Extended Training
- Additional epochs for convergence
- Early stopping and learning rate scheduling
- Best model saved as:


---

## 📊 Model Evaluation & Results

The final model was evaluated after extended fine-tuning using multiple performance metrics to ensure reliability for medical imaging tasks.

---

### 🔹 Confusion Matrix

![Confusion Matrix](assets/evaluation/confusion_matrix.png)

**Observations:**
- Strong diagonal dominance indicates high correct classification rates
- Minimal confusion between **CNV ↔ DME**
- Most confusion occurs between **Drusen and Normal**, which is expected due to subtle early-stage AMD features

---

### 🔹 Per-Class Accuracy

![Per-Class Accuracy](assets/evaluation/per_class_accuracy.png)

| Class | Accuracy |
|------|----------|
| CNV | **94.07%** |
| DME | **88.72%** |
| DRUSEN | **72.83%** |
| NORMAL | **99.03%** |

**Overall Accuracy:** **~94.11%**

---

### 🔹 ROC Curves & AUC Scores

![ROC Curves](assets/evaluation/roc_curves.png)

| Class | AUC |
|------|-----|
| CNV | **0.9963** |
| DME | **0.9911** |
| DRUSEN | **0.9653** |
| NORMAL | **0.9940** |

High AUC values indicate excellent class separability even under class imbalance.

---

### 🔹 Example Prediction Output

Predicted Class: DRUSEN
Confidence: 92.29%

Class Probabilities:
CNV : 0.51%
DME : 0.26%
DRUSEN : 92.29%
NORMAL : 6.93%

The same probability visualization logic is used in both:
- Offline evaluation notebooks
- Live Streamlit inference

This ensures consistency between evaluation and deployment.

---

## 🧪 Preprocessing Consistency

To ensure stable predictions, inference preprocessing exactly matches training preprocessing:

- RGB images
- Resized to **224 × 224**
- **No pixel normalization**

This avoids distribution mismatch and prediction collapse.

---

## ⚠️ Confidence-Based Safety Check

- Predictions below **70% confidence** are rejected
- Users are prompted to upload a clearer OCT scan
- Prevents forced classification of invalid or out-of-distribution images

---

## 🖥️ Tech Stack

- Python 3.10
- TensorFlow / Keras
- Streamlit
- NumPy
- Pillow
- Matplotlib

---

## 📁 Project Structure

OCULAR/
│
├── app.py
├── model/
│ ├── model_loader.py
│ └── best_model_extended.keras
│
├── utils/
│ ├── preprocessing.py
│ └── validation.py
│
├── config/
│ ├── styles.py
│ └── constants.py
│
├── assets/
│ ├── ui_home.png
│ ├── ui_prediction.png
│ ├── ui_probability.png
│ └── evaluation/
│ ├── confusion_matrix.png
│ ├── per_class_accuracy.png
│ └── roc_curves.png
│
├── requirements.txt
└── README.md

---

## ▶️ Running the Application

```bash
pip install -r requirements.txt
streamlit run app.py
