# Real-Time Face Verification System

## Project Overview
This project is a real-time face verification application developed using Python, OpenCV and DeepFace.

It compares a live face captured through a webcam with a previously stored reference photograph and displays the verification result.

## Technologies Used
- Python
- OpenCV
- DeepFace
- VGG-Face Deep Learning Model

## Features
- Live webcam access
- Face verification
- Real-time verification status
- Access Granted message for a verified match
- Access Denied message for a non-match
- ESC key to exit the application

## How It Works
1. The user provides a reference photograph.
2. The application accesses the webcam.
3. It captures live video frames.
4. DeepFace compares the live face with the reference image.
5. The application displays the verification result.

## Installation

```bash
pip install -r requirements.txt
```

## Run the Project

Place your reference photograph named `my_profile.jpg` in the project folder.

Run:

```bash
python face_verification.py
```

Press ESC to close the application.

## Limitations
This is an educational face-verification demonstration. It does not include liveness detection or production-grade biometric security.

## Developed By
[Your Name]
