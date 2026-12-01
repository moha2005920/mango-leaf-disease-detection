# 🥭 Mango AI – Mango Leaf Disease Detection

### Deep Learning | Computer Vision | CNN | TensorFlow | Flask

An AI-powered web application that detects and classifies mango leaf diseases using a Convolutional Neural Network (CNN). The system allows users to upload an image of a mango leaf and receive a predicted disease class, confidence score, class probabilities, symptoms, and general recommendations.

---

## 📌 Project Overview

Mango AI is a Computer Vision project designed to support the identification of common mango leaf diseases through Deep Learning.

The application uses a trained CNN model to analyze uploaded leaf images and classify them into one of eight categories.

The trained model is integrated into a Flask web application, providing an interactive interface for image uploading and real-time prediction.

**The goal:** Build an end-to-end Deep Learning application, from model training and evaluation to backend integration and web-based inference.

---
  
## 📸 Screenshots

### Homepage
![Homepage](screenshots/homepage.png)

### Prediction Result
![Prediction](screenshots/prediction.png)

### Class Probabilities
![Probabilities](screenshots/probabilities.png)

## ✨ Features

- **8-Class Disease Classification:** Identifies eight mango leaf categories.
- **Image Upload:** Upload mango leaf images in JPG, JPEG, or PNG format.
- **AI Prediction:** Uses a trained CNN model to predict the leaf category.
- **Confidence Score:** Displays the confidence score of the predicted class.
- **Class Probabilities:** Visualizes the prediction probabilities for all eight classes.
- **Disease Information:** Provides a brief description of the predicted category.
- **Symptoms Information:** Displays common symptoms associated with the predicted category.
- **Recommendations:** Provides general plant-care recommendations.
- **Interactive Web Interface:** Modern UI with animations and responsive design.

---

## 🦠 Supported Classes

The model supports the following eight categories:

| # | Class | Description |
|---|---|---|
| 1 | Anthracnose | Fungal disease |
| 2 | Bacterial Canker | Bacterial disease |
| 3 | Cutting Weevil | Insect pest damage |
| 4 | Die Back | Branch and leaf drying |
| 5 | Gall Midge | Insect pest damage |
| 6 | Healthy | Healthy mango leaf |
| 7 | Powdery Mildew | Fungal disease |
| 8 | Sooty Mould | Fungal growth associated with insect honeydew |

---

## 📊 Model Performance

The trained CNN model was evaluated on a separate test dataset.

| Metric | Result |
|---|---:|
| Test Accuracy | **96.40%** |
| Test Loss | 0.20414 |
| Number of Classes | 8 |
| Test Samples | 971 |
| Input Image Size | 224 × 224 |
| Image Channels | RGB |

### Classification Report

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| Anthracnose | 0.98 | 0.99 | 0.98 |
| Bacterial Canker | 0.96 | 0.94 | 0.95 |
| Cutting Weevil | 1.00 | 0.97 | 0.99 |
| Die Back | 1.00 | 1.00 | 1.00 |
| Gall Midge | 0.95 | 0.94 | 0.94 |
| Healthy | 0.99 | 0.99 | 0.99 |
| Powdery Mildew | 0.90 | 0.95 | 0.92 |
| Sooty Mould | 0.95 | 0.93 | 0.94 |

**Note:** These metrics represent performance on the project's test dataset. Results on new real-world images may differ.

---

## 🧠 Deep Learning Workflow

The project follows an end-to-end image classification workflow:

1. Dataset loading and organization.
2. Image inspection and preprocessing.
3. Image resizing to 224 × 224 pixels.
4. RGB image conversion.
5. Pixel normalization by dividing pixel values by 255.
6. CNN model training.
7. Model evaluation using classification metrics.
8. Saving the trained model in Keras format.
9. Integrating the model into a Flask application.
10. Building a web interface for image-based predictions.

---

## 🛠️ Technologies Used

### Artificial Intelligence & Deep Learning
- Python
- TensorFlow
- Keras
- Convolutional Neural Networks (CNN)
- NumPy

### Backend
- Flask
- Python
- REST-style HTTP endpoint
- JSON responses

### Frontend
- HTML5
- CSS3
- JavaScript

### Image Processing
- Image resizing
- RGB conversion
- Pixel normalization
- Image preprocessing

### Development Environment
- Google Colab
- Visual Studio Code
- Jupyter Notebook

---

## 🏗️ Project Structure

```text
Mango_Disease_Detection/
│
├── app.py
│
├── mango_disease_model.keras
│
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   │
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── uploads/
│
└── venv/
```

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone  https://github.com/USERNAME/mango-leaf-disease-detection.git
```

```bash
cd Mango_Disease_Detection
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install flask tensorflow numpy pillow
```

### 5. Add the Trained Model

Make sure the trained model file is located in the project root directory:

```text
mango_disease_model.keras
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open the Application

Visit:

```text
http://127.0.0.1:5000
```

The application should now be running locally.

---

## 🔄 How It Works

The application follows this prediction pipeline:

```text
User Uploads Mango Leaf Image
             |
             v
       Flask Backend
             |
             v
     Image Preprocessing
       (224 × 224 RGB)
             |
             v
      Pixel Normalization
             |
             v
       Trained CNN Model
             |
             v
       Model Prediction
             |
             v
      Predicted Class
             |
       +-----+------+
       |            |
       v            v
  Confidence    Probabilities
       |            |
       +-----+------+
             |
             v
     Disease Information
             |
             v
       Web Interface
```

---

## 🔌 API Documentation

### Prediction Endpoint

**Endpoint:**

```http
POST /predict
```

**Content-Type:**

```text
multipart/form-data
```

**Request Parameter:**

| Parameter | Type | Description |
|---|---|---|
| image | File | Uploaded mango leaf image |

### Successful Response

Example:

```json
{
    "predicted_class": "Gall_Midge",
    "confidence": 93.37,
    "probabilities": {
        "Anthracnose": 0.50,
        "Bacterial_Canker": 0.30,
        "Cutting_Weevil": 0.20,
        "Die_Back": 0.10,
        "Gall_Midge": 93.37,
        "Healthy": 0.20,
        "Powdery_Mildew": 3.00,
        "Sooty_Mould": 2.33
    },
    "image_url": "/static/uploads/example.jpg",
    "description": "Disease description",
    "symptoms": "Disease symptoms",
    "recommendation": "General recommendation"
}
```

*The response values above are illustrative and are not a fixed prediction.*

### Error Responses

| Status Code | Description |
|---|---|
| 400 | No image uploaded or invalid image format |
| 500 | Internal prediction or processing error |

---

## 🚀 Future Improvements

Potential enhancements for future versions:

- Deploy the application to a cloud hosting platform.
- Add automated model testing.
- Improve upload validation and file handling.
- Add prediction history.
- Support additional plant species and diseases.
- Improve model generalization using more diverse real-world images.
- Add model monitoring and performance tracking.
- Build a more comprehensive disease information database.

---

## ⚠️ Disclaimer

Mango AI is an educational and experimental AI project.

Its predictions and recommendations are intended for informational purposes only. The system is not a substitute for professional agricultural diagnosis or expert advice.

Model predictions may be affected by image quality, lighting conditions, background variations, and differences between training images and real-world images.

---

## 👨‍💻 Author

**Mohammed Kamel Salman**

Junior Data Scientist | AI & Machine Learning

- GitHub: https://github.com/moha2005920
- LinkedIn: [Mohammed Kamel](https://www.linkedin.com/in/mohammed-kamel-2005m/)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.

**Built with Python, Deep Learning, and Computer Vision.**
