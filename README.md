# Smart Glasses - Object & Text Recognition with Speech

A computer vision application that uses your Mac's webcam to detect objects and read text, then provides audio feedback through text-to-speech. Perfect for accessibility applications or smart glasses prototypes.

## Features

- **Real-time Object Detection**: Detects 20 different object classes using MobileNet SSD
- **OCR Text Recognition**: Reads and speaks text visible in the camera feed
- **Audio Feedback**: Text-to-speech output for detected objects and text
- **Live Video Feed**: Real-time visualization with bounding boxes and labels

## Prerequisites

### 1. Install Homebrew (if not already installed)
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2. Install Tesseract OCR
```bash
brew install tesseract
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

## Setup

### 1. Download Model Files
The application requires two model files for object detection. Download them to the `models/` folder:

```bash
# Create models directory (if not exists)
mkdir -p models

# Download prototxt file
curl -o models/MobileNetSSD_deploy.prototxt.txt https://raw.githubusercontent.com/opencv/opencv_extra/master/testdata/dnn/MobileNetSSD_deploy.prototxt.txt

# Download model file (large file ~10MB)
curl -o models/MobileNetSSD_deploy.caffemodel https://github.com/opencv/opencv_3rdparty/raw/dnn_samples_face_detector_20170830/opencv_extra/testdata/dnn/MobileNetSSD_deploy.caffemodel
```

### 2. Verify Installation
Check that Tesseract is properly installed:
```bash
tesseract --version
```

## Usage

Run the application:
```bash
python smart_glasses.py
```

### Controls
- **Press 'q'**: Quit the application
- **Camera**: The app will use your default camera (index 0)

### What It Does
1. **Object Detection**: Continuously scans for objects and draws green bounding boxes around detected items
2. **Text Recognition**: Uses OCR to read any text visible in the camera feed
3. **Audio Output**: Speaks the names of detected objects and reads text aloud
4. **Visual Feedback**: Shows detected objects with labels and text overlays

## Supported Object Classes

The model can detect these 20 object types:
- Person, car, bus, train, bicycle, motorbike, aeroplane
- Cat, dog, horse, cow, sheep, bird
- Bottle, chair, dining table, sofa, potted plant
- TV monitor, boat

## Troubleshooting

### Camera Issues
If the camera doesn't work, try changing the camera index in the code:
```python
cap = cv2.VideoCapture(1)  # Try index 1 or 2
```

### Tesseract Path Issues
If you get Tesseract path errors, find your installation:
```bash
which tesseract
```
Then update the path in `smart_glasses.py`:
```python
pytesseract.pytesseract.tesseract_cmd = "/your/path/to/tesseract"
```

### Model File Issues
Ensure both model files are in the `models/` directory:
- `MobileNetSSD_deploy.prototxt.txt`
- `MobileNetSSD_deploy.caffemodel`

## Requirements

- macOS (tested on macOS 12+)
- Python 3.7+
- Webcam
- Homebrew
- Tesseract OCR

## Dependencies

- opencv-python==4.8.1.78
- numpy==1.24.3
- pytesseract==0.3.10
- pyttsx3==2.90

## License

This project is open source and available under the MIT License.
