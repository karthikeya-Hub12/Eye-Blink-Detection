# 👁️ Eye Blink Detection using OpenCV

## 📌 Overview

Eye Blink Detection is a Computer Vision application that detects human eye blinks in real time using a webcam. The system uses facial landmark detection and image processing techniques to monitor eye movements and identify blinking events.

This project demonstrates practical applications of Computer Vision, OpenCV, and facial feature analysis for human-computer interaction, driver drowsiness monitoring, and attention tracking systems.

---

## 🚀 Key Features

* Real-time eye blink detection
* Face detection using webcam feed
* Facial landmark tracking
* Eye Aspect Ratio (EAR) calculation
* Live video processing
* Blink counting functionality
* Lightweight and fast execution
* Computer Vision-based solution
* Easy to extend for drowsiness detection systems

---

## 🎯 Problem Statement

Driver fatigue, reduced attention, and prolonged screen usage can lead to safety risks and decreased productivity.

This project addresses the problem by continuously monitoring eye activity and detecting blinks in real time. The system can serve as a foundation for:

* Driver drowsiness detection
* Attention monitoring systems
* Human-computer interaction applications
* Smart surveillance systems
* Health and wellness monitoring

---

## 🏗️ System Workflow

```text
Webcam Input
      │
      ▼
Face Detection
      │
      ▼
Facial Landmark Detection
      │
      ▼
Eye Landmark Extraction
      │
      ▼
EAR Calculation
      │
      ▼
Blink Detection
      │
      ▼
Blink Count Display
```

---

## 🖼️ Screenshots

### Application Interface

Add screenshot here:

```text
images/application-interface.png
```

### Face and Eye Detection

Add screenshot here:

```text
images/eye-detection.png
```

### Blink Detection Output

Add screenshot here:

```text
images/blink-counter.png
```

---

## 🛠️ Technology Stack

### Programming Language

* Python

### Computer Vision

* OpenCV

### Machine Learning Libraries

* dlib
* NumPy
* SciPy

### Development Tools

* VS Code
* Git
* GitHub

---

## 📂 Project Structure

```text
Eye-Blink-Detection/
│
├── blink_detection.py
├── shape_predictor_68_face_landmarks.dat
├── requirements.txt
├── README.md
└── images/
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/karthikeya-Hub12/Eye-Blink-Detection.git
cd Eye-Blink-Detection
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Download Facial Landmark Model

Download:

```text
shape_predictor_68_face_landmarks.dat
```

Place it inside the project directory.

---

## ▶️ Running the Application

Run:

```bash
python blink_detection.py
```

The webcam will start automatically.

---

## 💡 How It Works

1. Captures video frames using webcam.
2. Detects the user's face.
3. Identifies facial landmarks around the eyes.
4. Calculates Eye Aspect Ratio (EAR).
5. Detects eye closure based on EAR threshold.
6. Counts and displays blink events in real time.

---

## 🔬 Eye Aspect Ratio (EAR)

EAR is used to determine whether the eye is open or closed.

Formula:

EAR = (||p2-p6|| + ||p3-p5||) / (2 × ||p1-p4||)

When the EAR falls below a predefined threshold, the system registers a blink.

---

## 🎯 Applications

* Driver Drowsiness Detection
* Smart Attendance Systems
* Human-Computer Interaction
* Attention Monitoring
* Security and Surveillance
* Healthcare Monitoring

---

## 📊 Results

* Real-time blink detection achieved.
* Accurate facial landmark tracking.
* Low computational overhead.
* Suitable for real-time applications.

---

## 🎯 Skills Demonstrated

* Computer Vision
* OpenCV
* Facial Landmark Detection
* Real-Time Video Processing
* Python Programming
* Image Processing
* Human-Computer Interaction
* Machine Learning Fundamentals
* Git & GitHub

---

## 🔮 Future Enhancements

* Driver Drowsiness Alert System
* Alarm Notification on Fatigue Detection
* Multiple Face Tracking
* Eye Gaze Tracking
* Head Pose Estimation
* Deep Learning-Based Blink Detection
* Mobile Application Integration

---

## 📄 Resume Description

**Eye Blink Detection using OpenCV**

Developed a real-time Eye Blink Detection system using OpenCV, dlib, and facial landmark detection techniques. Implemented Eye Aspect Ratio (EAR) analysis for accurate blink identification and integrated webcam-based video processing for real-time monitoring applications.

---

## 👨‍💻 Author

**Thaty Karthikeya**


