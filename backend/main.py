import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

import tensorflow as tf
import json
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import io
import csv

app = Flask(__name__)
CORS(app)

# Relative path to model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "ewaste_model.h5")
LABELS_PATH = os.path.join(os.path.dirname(__file__), "model", "labels.json")

model = tf.keras.models.load_model(MODEL_PATH)

with open(LABELS_PATH, "r") as f:
    labels = json.load(f)

# Load CO2 data
co2_data = {}
with open(os.path.join(os.path.dirname(__file__), "co2_data.csv"), 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        co2_data[row['product_type']] = float(row['co2_per_kg'])

# Recycling methods
recycling_methods = {
    "Laptop": "Recycle at certified e-waste facility or donate if working",
    "Smartphone": "Drop off at electronics store or use manufacturer recycling program",
    "Television": "Contact local recycling service or e-waste collection center",
    "Refrigerator": "Schedule pickup with appliance recycling service",
    "Washing_Machine": "Contact local scrap metal recycler",
    "Air_Fryer": "Recycle at e-waste center",
    "Blender": "Recycle at e-waste center",
    "Blower": "Recycle at e-waste center",
    "Bluetooth_Speaker": "Recycle at e-waste center",
    "Calculator": "Recycle at e-waste center",
    "Camera": "Recycle at e-waste center",
    "Coffee_Machine": "Recycle at e-waste center",
    "Computer_Monitor": "Recycle at e-waste center",
    "Computer_Mouse": "Recycle at e-waste center",
    "Credit_Debit_Card_Terminal": "Recycle at e-waste center",
    "Dash_Cam": "Recycle at e-waste center",
    "Digital_Alarm_Clock": "Recycle at e-waste center",
    "Dishwasher": "Recycle at e-waste center",
    "Doorbell": "Recycle at e-waste center",
    "Electric_Kettle": "Recycle at e-waste center",
    "Electric_Toothbrush": "Recycle at e-waste center",
    "Game_Console": "Recycle at e-waste center",
    "Hearing_Aid": "Recycle at e-waste center",
    "Induction_Cooktop": "Recycle at e-waste center",
    "Iron": "Recycle at e-waste center",
    "Keyboard": "Recycle at e-waste center",
    "Landline_Telephone": "Recycle at e-waste center",
    "Laptop_Charger": "Recycle at e-waste center",
    "LED_Light_Bulb": "Recycle at e-waste center",
    "Microwave_Oven": "Recycle at e-waste center",
    "Phone_Charger": "Recycle at e-waste center",
    "Power_Bank": "Recycle at e-waste center",
    "Printer": "Recycle at e-waste center",
    "Projector": "Recycle at e-waste center",
    "Remote_Control": "Recycle at e-waste center",
    "Remote_Controlled_Toy": "Recycle at e-waste center",
    "Router": "Recycle at e-waste center",
    "Security_Camera": "Recycle at e-waste center",
    "Smart_Speaker": "Recycle at e-waste center",
    "Smartwatch": "Recycle at e-waste center",
    "Tablet": "Recycle at e-waste center",
    "Toaster": "Recycle at e-waste center",
    "Trimmer": "Recycle at e-waste center",
    "USB_Flash_Drive": "Recycle at e-waste center",
    "Video_Doorbell": "Recycle at e-waste center",
    "Webcam": "Recycle at e-waste center",
    "Wireless_Earbuds": "Recycle at e-waste center",
}

nearest_plants = [
    "ABC Recycling Center, 123 Main St, City",
    "GreenTech E-Waste, 456 Elm St, City",
    "EcoRecycle Hub, 789 Oak St, City",
    "Sustainable Solutions, 101 Pine St, City",
]

@app.route("/predict", methods=["POST"])
def predict():
    try:
        if 'image' not in request.files:
            return jsonify({"error": "No image provided"}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({"error": "No image selected"}), 400

        # Preprocess image
        image = Image.open(io.BytesIO(file.read())).convert('RGB')
        image = image.resize((224, 224))  # Adjust size based on model input
        image_array = np.array(image) / 255.0
        image_array = np.expand_dims(image_array, axis=0)

        # Predict
        predictions = model.predict(image_array)
        class_index = np.argmax(predictions[0])
        confidence = float(predictions[0][class_index])

        # Get class name
        class_name = [k for k, v in labels.items() if v == class_index][0]

        # Get weight
        weight = request.form.get('weight', '0')
        weight_float = float(weight)

        # Calculate CO2 saved
        co2_saved = weight_float * co2_data.get(class_name, 0)

        # Get recycling method
        recycling_method = recycling_methods.get(class_name, "Recycle at local e-waste center")

        # Get nearest plant
        nearest_plant = nearest_plants[0]

        return jsonify({
            "class": class_name,
            "confidence": confidence,
            "weight": weight_float,
            "co2_saved": round(co2_saved, 2),
            "recycling_method": recycling_method,
            "nearest_plant": nearest_plant
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
