# YOLO Object Detection Web Application

This is a simple web application built with Flask and Ultralytics YOLOv8 to perform object detection on uploaded images. Users can select different YOLOv8 models (nano, medium, or a custom license plate model) and upload images for real-time object detection and visualization.

## Features

* **Image Upload:** Upload one or more images.

* **Model Selection:** Choose between **`YOLOv8n`** (nano), **`YOLOv8m`** (medium), or a custom **`YOLOv8` model trained for license plate detection**.

* **Object Detection:** The chosen YOLO model detects objects in the uploaded image(s).

* **Annotated Results:** Displays the uploaded image/images with bounding boxes and labels for all detected objects.

* **Detection Details:** Provides a list of detected objects, their confidence scores, and bounding box coordinates.

## Setup Instructions

Follow these steps to set up and run the application on your local machine.

### Prerequisites

* **Conda:** I recommended using Anaconda for environment management.

### 1. Clone the Repository

If your code is in a Git repository, clone it:

```
git clone <>
cd <>
```

2. Create and Activate Conda Environment

Run the following commands in your terminal:

```
conda env create -f environment.yml
conda activate techtestenv
```

3. Run the Application
Once your Conda environment is active, you can run the Flask application:

```
flask --app main run
```

You should see output similar to this, indicating the server is running:
```
 * Serving Flask app 'main'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

4. Access the Web Application

Open your web browser and navigate to: http://127.0.0.1:5000

5. Use the Web Application and Download YOLOv8 Models

For a detailed guide on how to use the web application, navigate to the `/guide` page.

The application uses pre-trained YOLOv8 models, yolov8n.pt and yolov8m.pt will be downloaded automatically by Ultralytics when YOLO('yolov8n.pt') or YOLO('yolov8m.pt') is first called. To do so, follow the **guide** and choose one of the 2 pre-trained YOLOv8 models, the custom model will not require a download.

### Example Results

Here are examples of what the output might look like in **Terminal**.

1. Example: using YOLOv8m or YOLOv8n

This example demonstrates the YOLOv8m/YOLOv8n model's output.

Input: An image uploaded via the main application page.
Model Selected: YOLOv8 Medium

Backend Console Output:
```
0: 640x640 1 truck, 120.4ms
Speed: 1.3ms preprocess, 120.4ms inference, 1.2ms postprocess per image at shape (1, 3, 640, 640)
[
  {
    "label": "truck",
    "confidence": 0.75,
    "bounding_box": [
      33.01,
      101.69,
      606.27,
      555.78
    ]
  }
]
```
