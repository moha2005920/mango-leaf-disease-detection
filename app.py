
import os
import numpy as np
import tensorflow as tf

from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

# Initialize Flask
app = Flask(__name__)

# Upload settings
UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load trained model
model = tf.keras.models.load_model("mango_disease_model.keras")

# Class names (same order used during training)
classes = [
    "Anthracnose",
    "Bacterial_Canker",
    "Cutting_Weevil",
    "Die_Back",
    "Gall_Midge",
    "Healthy",
    "Powdery_Mildew",
    "Sooty_Mould"
]

# Disease information
disease_info = {
    "Anthracnose": {
        "description": "A fungal disease that affects mango leaves and other plant parts.",
        "symptoms": "Dark brown or black spots on leaves.",
        "recommendation": "Remove infected leaves and improve air circulation."
    },

    "Bacterial_Canker": {
        "description": "A bacterial disease that affects mango leaves and branches.",
        "symptoms": "Dark lesions and spots that may develop into cankers.",
        "recommendation": "Remove infected parts and avoid excessive leaf wetness."
    },

    "Cutting_Weevil": {
        "description": "An insect pest that damages mango leaves.",
        "symptoms": "Cut or damaged leaf edges.",
        "recommendation": "Inspect the plant regularly and manage the pest appropriately."
    },

    "Die_Back": {
        "description": "A disease that causes gradual drying of branches and leaves.",
        "symptoms": "Drying leaves and branches, starting from the tips.",
        "recommendation": "Prune affected branches and maintain plant health."
    },

    "Gall_Midge": {
        "description": "An insect pest whose larvae damage mango leaves.",
        "symptoms": "Small galls or abnormal growth on leaves.",
        "recommendation": "Remove heavily affected leaves and monitor new growth."
    },

    "Healthy": {
        "description": "The mango leaf appears healthy.",
        "symptoms": "No visible disease symptoms detected.",
        "recommendation": "Continue regular plant care and monitoring."
    },

    "Powdery_Mildew": {
        "description": "A fungal disease that affects young mango leaves.",
        "symptoms": "White powder-like patches on leaf surfaces.",
        "recommendation": "Improve air circulation and seek appropriate disease management advice."
    },

    "Sooty_Mould": {
        "description": "A fungal growth that develops on honeydew produced by certain insects.",
        "symptoms": "Black, soot-like coating on leaf surfaces.",
        "recommendation": "Manage the honeydew-producing insects and clean affected areas appropriately."
    }
}


# Check allowed image extensions
def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Prediction API
@app.route("/predict", methods=["POST"])
def predict():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({"error": "No image selected"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Invalid image format"}), 400

    filename = secure_filename(file.filename)
    image_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(image_path)

    try:
        # Load and preprocess image
        image = tf.keras.utils.load_img(
            image_path,
            target_size=(224, 224)
        )

        image = tf.keras.utils.img_to_array(image)
        image = image / 255.0
        image = np.expand_dims(image, axis=0)

        # Make prediction
        predictions = model.predict(image, verbose=0)

        predicted_index = int(np.argmax(predictions[0]))

        predicted_class = classes[predicted_index]

        confidence = float(
            predictions[0][predicted_index] * 100
        )

        # Get information about predicted disease
        info = disease_info[predicted_class]

        # Get probabilities for all classes
        probabilities = {
            classes[i]: float(predictions[0][i] * 100)
            for i in range(len(classes))
        }

        # Return prediction result
        return jsonify({
            "predicted_class": predicted_class,
            "confidence": round(confidence, 2),
            "probabilities": probabilities,
            "image_url": "/" + image_path.replace("\\", "/"),
            "description": info["description"],
            "symptoms": info["symptoms"],
            "recommendation": info["recommendation"]
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Run Flask application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
