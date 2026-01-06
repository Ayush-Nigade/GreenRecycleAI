# E-Waste Detection and Emission Calculation

An AI-powered web application for classifying e-waste items from images, calculating CO2 emissions saved through recycling, and providing recycling recommendations.

## Features

- **Image Classification**: Upload images of electronic waste items to classify them into 47 different categories
- **CO2 Emission Calculation**: Calculate potential CO2 emissions saved by recycling based on item weight and type
- **Recycling Recommendations**: Get specific recycling instructions for each type of e-waste
- **Nearest Recycling Centers**: Find nearby recycling facilities
- **Modern UI**: Beautiful, responsive web interface with gradient designs and animations

## Tech Stack

### Backend
- **Flask**: Python web framework for API development
- **TensorFlow**: Deep learning framework for image classification
- **Pillow**: Image processing library
- **NumPy**: Numerical computing library

### Frontend
- **React**: JavaScript library for building user interfaces
- **Vite**: Fast build tool and development server
- **CSS3**: Modern styling with gradients and animations

### Model
- **YOLOv8**: Object detection model trained on electronic waste dataset
- **47 Classes**: Comprehensive coverage of electronic devices and appliances

## Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- Git

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Ensure the model files are in place:
   - `model/ewaste_model.h5` (TensorFlow model)
   - `model/labels.json` (class labels)
   - `co2_data.csv` (CO2 emission data)

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

## Usage

### Running the Application

1. **Start the Backend Server**:
   ```bash
   cd backend
   python main.py
   ```
   The server will run on `http://127.0.0.1:5000`

2. **Start the Frontend**:
   ```bash
   cd frontend
   npm run dev
   ```
   The frontend will be available at `http://localhost:5173`

### Using the Application

1. Open the web application in your browser
2. Upload an image of an electronic waste item
3. Enter the weight of the item in kilograms
4. Click "Analyze" to get classification results
5. View the results including:
   - Item classification and confidence score
   - CO2 emissions saved by recycling
   - Recommended recycling method
   - Nearest recycling center

## API Endpoints

### POST /predict
Classify an e-waste item and calculate recycling benefits.

**Request:**
- Content-Type: `multipart/form-data`
- Parameters:
  - `image`: Image file (JPEG, PNG, etc.)
  - `weight`: Weight in kilograms (float)

**Response:**
```json
{
  "class": "Laptop",
  "confidence": 0.95,
  "weight": 2.0,
  "co2_saved": 24.0,
  "recycling_method": "Recycle at certified e-waste facility or donate if working",
  "nearest_plant": "ABC Recycling Center, 123 Main St, City"
}
```

## Project Structure

```
ewaste-app/
├── backend/
│   ├── main.py                 # Flask API server
│   ├── requirements.txt        # Python dependencies
│   ├── co2_data.csv           # CO2 emission data
│   ├── mapping.json           # Additional item data
│   ├── gen_labels_from_data.py # Label generation script
│   ├── model/
│   │   ├── ewaste_model.h5    # Trained TensorFlow model
│   │   └── labels.json        # Class labels mapping
│   ├── uploads/               # Uploaded images directory
│   └── test_images/           # Test images
├── frontend/
│   ├── index.html             # HTML template
│   ├── package.json           # Node.js dependencies
│   ├── src/
│   │   ├── main.jsx           # React entry point
│   │   ├── App.jsx            # Main React component
│   │   ├── App.css            # Application styles
│   │   └── components/
│   │       ├── UploadForm.jsx # File upload component
│   │       └── Result.jsx     # Results display component
│   └── public/                # Static assets
├── training/
│   └── Electronics_data/      # Training dataset
├── notebooks/                 # Jupyter notebooks
├── TODO.md                    # Project tasks and status
└── README.md                  # This file
```

## Model Training

The classification model was trained using YOLOv8 on a dataset of electronic waste images organized into 47 categories including:

- Air_Fryer, Blender, Blower
- Laptop, Smartphone, Television
- Refrigerator, Washing_Machine
- And many more electronic devices...

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Dataset sourced from various electronic waste classification projects
- CO2 emission data based on environmental impact studies
- Recycling center information for demonstration purposes

