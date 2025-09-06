# Model Files Required

This folder should contain the following files for object detection:

1. **MobileNetSSD_deploy.prototxt.txt** - Network architecture file
2. **MobileNetSSD_deploy.caffemodel** - Pre-trained model weights

## Download Instructions

Download these files from the OpenCV DNN samples:

```bash
# Download the prototxt file
wget https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/object_detection.py

# Or download directly:
wget https://raw.githubusercontent.com/opencv/opencv_extra/master/testdata/dnn/MobileNetSSD_deploy.prototxt.txt

# Download the model file (this is a large file ~10MB)
wget https://github.com/opencv/opencv_3rdparty/raw/dnn_samples_face_detector_20170830/opencv_extra/testdata/dnn/MobileNetSSD_deploy.caffemodel
```

## Alternative Download

You can also find these files in the OpenCV samples directory if you have OpenCV installed:

- **prototxt**: Usually in `opencv/samples/dnn/`
- **caffemodel**: Download from OpenCV's GitHub releases

Place both files in this `models/` directory before running the smart glasses application.
