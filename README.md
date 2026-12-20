# YOLO Object Detection and Tracking

### CodeAlpha Internship – Task 4
**Domain:** Artificial Intelligence / Machine Learning

A Python-based Object Detection and Tracking application developed using YOLOv8, OpenCV, and ByteTrack.

This project detects objects in images, tracks moving objects in videos, and performs real-time object detection and tracking using a webcam.

---

## 🚀 Features

### 1. Image Object Detection
- Detects multiple objects in images.
- Draws bounding boxes around detected objects.
- Displays object names and confidence scores.
- Saves the annotated image automatically.

### 2. Video Object Tracking
- Detects objects across video frames.
- Tracks moving objects using ByteTrack.
- Assigns tracking IDs to detected objects.
- Displays object names and confidence scores.
- Saves the processed video automatically.

### 3. Real-Time Webcam Tracking
- Performs real-time object detection using a webcam.
- Tracks people and other objects.
- Displays bounding boxes and tracking IDs.
- Records and saves the processed webcam video.
- Press `Q` or `ESC` to stop tracking.

### Additional Features
- Simple command-line menu.
- Automatic creation of input and output folders.
- Frame-by-frame video processing.
- Reuses the YOLO model throughout the application.
- Organized output directories.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14.7 | Programming language |
| YOLOv8 (Ultralytics) | Object detection |
| OpenCV | Image and video processing |
| ByteTrack | Object tracking |
| PyTorch | Deep learning framework |

---

## 📁 Project Structure

```text
CodeAlpha_ObjectDetection/
│
├── input/
│   ├── test.jpg
│   └── test.mp4
│
├── output/
│   ├── image_detection/
│   ├── video_tracking/
│   └── webcam_tracking/
│
├── screenshots/
│   ├── 01_image_detection.png
│   ├── 02_video_tracking.png
│   └── 03_webcam_tracking.png
│
├── main.py
├── requirements.txt
└── README.md
```

*Note: Output files are generated automatically when the application runs. Input files and screenshots should be added separately.*

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.14.7
- Visual Studio Code or another Python IDE.
- A webcam for real-time tracking.
- Internet connection for the initial YOLO model download.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd CodeAlpha_ObjectDetection
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python main.py
```

The application automatically downloads the pretrained YOLOv8 Nano model (`yolov8n.pt`) during its first run if the model file is not already available.

---

## 🖥️ How to Use

After running `python main.py`, the following menu appears:

```text
========================================
             MAIN MENU
========================================

1. Detect objects in an image
2. Track objects in a video
3. Real-time tracking using webcam
4. Exit

Enter your choice (1-4):
```

### Option 1: Image Object Detection

1. Place an image inside the `input` folder.
2. Select option `1`.
3. Enter the image path.

Example:

```text
input/test.jpg
```

4. The application detects objects and displays their confidence scores.
5. The annotated image is saved in:

```text
output/image_detection/
```

### Option 2: Video Object Tracking

1. Place an MP4 video inside the `input` folder.
2. Select option `2`.
3. Enter the video path.

Example:

```text
input/test.mp4
```

4. YOLO detects objects and ByteTrack tracks them across frames.
5. Press `Q` or `ESC` to stop tracking.
6. The processed video is saved in:

```text
output/video_tracking/
```

### Option 3: Real-Time Webcam Tracking

1. Select option `3`.
2. Allow the application to access your webcam.
3. The application starts detecting and tracking objects.
4. Bounding boxes and tracking IDs are displayed.
5. Press `Q` or `ESC` to stop tracking.
6. The recorded video is saved in:

```text
output/webcam_tracking/
```

---

## 📸 Project Screenshots

### 1. Image Object Detection

![YOLO Image Object Detection](screenshots/01_image_detection.png)

### 2. Video Object Tracking

![YOLO Video Object Tracking](screenshots/02_video_tracking.png)

### 3. Real-Time Webcam Object Tracking

![YOLO Real-Time Webcam Tracking](screenshots/03_webcam_tracking.png)

---

## 🧠 Model Information

**YOLOv8 Nano (`yolov8n.pt`)**

This project uses the lightweight YOLOv8 Nano pretrained model for object detection.

**ByteTrack**

ByteTrack is used to associate detected objects across consecutive video frames and assign tracking IDs.

---

## 🧪 Testing and Results

The application has been tested successfully using image detection, video tracking, and real-time webcam tracking.

| Test | Result |
|---|---|
| Image Object Detection | Successful |
| Video Object Tracking | Successful |
| Webcam Object Tracking | Successful |
| Bounding Box Visualization | Successful |
| Object Confidence Scores | Successful |
| Tracking ID Visualization | Successful |
| Output File Saving | Successful |

### Sample Testing Results

- Image detection successfully identified 27 object instances in the test image.
- Video tracking successfully processed 214 frames in one test.
- Webcam tracking successfully processed 264 frames in one test.

*These are results from individual test runs and may vary with different images, videos, and recording durations.*

---

## 🔮 Future Improvements

- Develop a graphical user interface (GUI).
- Add object counting functionality.
- Add customizable object detection filters.
- Generate object detection statistics and reports.
- Improve processing performance and visualization.
- Add support for additional video sources.

---

## 👨‍💻 Internship Information

**Organization:** CodeAlpha  
**Internship Domain:** Artificial Intelligence / Machine Learning  
**Task:** Task 4 – Object Detection and Tracking

### Developed Using

Python | YOLOv8 | OpenCV | ByteTrack | PyTorch

---

**Thank you for visiting this project!**