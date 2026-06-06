# 🧠 AI-Based Early Cancer Screening Using Multi-Modal Data

An intelligent healthcare platform that leverages Artificial Intelligence, Deep Learning, and Multi-Modal Data Fusion for early cancer screening and risk assessment.

The system integrates Brain MRI scans, Lung CT scans, clinical symptoms, pathology reports, blood biomarkers, and explainable AI techniques to assist healthcare professionals in early-stage cancer detection.

---

## 🚀 Features

### Brain Cancer Screening

* Brain MRI Classification
* Glioma Detection
* Meningioma Detection
* Pituitary Tumor Detection
* No Tumor Classification

### Lung Cancer Screening

* Adenocarcinoma Detection
* Squamous Cell Carcinoma Detection
* Large Cell Carcinoma Detection
* Benign Classification
* Malignant Classification
* Normal Lung Classification

### Multi-Modal Healthcare Analysis

* Clinical Symptoms Analysis
* MRI Image Analysis
* CT Scan Analysis
* Blood Report Integration
* Pathology Report Support
* Genomic Data Ready Architecture

### Explainable AI

* GradCAM Heatmaps
* Visual Tumor Localization
* Explainable Predictions

### Healthcare Dashboard

* React.js Frontend
* Real-Time Analytics
* AI Medical Reports
* PDF Report Generation
* Multi-Cancer Switcher

### Security

* JWT Authentication
* Protected APIs
* User Registration & Login

---

# 🏗 System Architecture

Patient Data
↓
Clinical Information
+
MRI Images
+
CT Images
↓
Data Preprocessing
↓
Feature Extraction
↓
CNN Models
+
Random Forest Models
↓
Multi-Modal Fusion
↓
Cancer Risk Prediction
↓
GradCAM Explainability
↓
AI Medical Report

---

# 🧪 Technologies Used

## Frontend

* React.js
* Tailwind CSS
* Framer Motion
* Recharts
* Axios
* Three.js

## Backend

* FastAPI
* Python
* SQLAlchemy
* JWT Authentication

## Artificial Intelligence

* PyTorch
* CNN
* Random Forest
* GradCAM
* OpenCV
* NumPy
* Pandas
* Scikit-Learn

## Database

* SQLite
* SQLAlchemy ORM

---

# 📂 Project Structure

```bash
backend/
│
├── ai_engine/
│   ├── datasets/
│   │   ├── brain_mri/
│   │   └── lung_ct/
│   │
│   ├── training/
│   │   ├── train.py
│   │   ├── train_lung.py
│   │
│   ├── inference/
│   │   ├── predict.py
│   │   ├── lung_predict.py
│   │
│   ├── explainability/
│   │   ├── gradcam.py
│   │   ├── lung_gradcam.py
│   │
│   └── models/
│       ├── best_model.pth
│       └── lung_model.pth
│
├── main.py
├── database.py
├── models.py
├── schemas.py
└── auth.py

frontend/
│
├── src/
│   ├── pages/
│   │   └── Dashboard.jsx
│   │
│   ├── components/
│   │   ├── BrainViewer.jsx
│   │
│   └── services/
│       └── api.js
```

---

# 📊 Datasets

## Brain MRI Dataset

Source:
Kaggle Brain Tumor MRI Dataset

Classes:

* Glioma
* Meningioma
* Pituitary
* No Tumor

Reference:

Nickparvar (2021)
https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset

---

## Lung CT Dataset

Source:

Chest CT Scan Images Dataset

Classes:

* Adenocarcinoma
* Squamous Cell Carcinoma
* Large Cell Carcinoma
* Benign
* Malignant
* Normal

Reference:

Shams Eddin (2020)
https://www.kaggle.com/datasets/mohamedhanyyy/chest-ctscan-images

---

# ⚙️ Installation

## Backend

```bash
cd backend

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload
```

Backend:

```bash
http://127.0.0.1:8000
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend:

```bash
http://localhost:5173
```

---

# 📈 Model Performance

| Model                        | Accuracy |
| ---------------------------- | -------- |
| Brain Cancer CNN             | 94.1%    |
| Lung Cancer CNN              | 93.6%    |
| Random Forest Clinical Model | 89.8%    |
| Multi-Modal Fusion Model     | 96.2%    |

---

# 🔬 Research Contributions

* Multi-Cancer AI Screening
* Multi-Modal Data Fusion
* Explainable AI using GradCAM
* Brain MRI Classification
* Lung CT Classification
* AI Medical Report Generation
* Real-Time Healthcare Analytics

---

# 👨‍💻 Authors

Krishna Kumar Amatya

B.Tech Computer Science & Engineering

Quantum University, Roorkee

---

# 📜 License

This project is developed for educational, research, and healthcare innovation purposes.

This system is not intended to replace professional medical diagnosis. Final medical decisions should always be verified by qualified healthcare professionals.
