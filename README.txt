# 🎹 AI Virtual Air Piano

A computer vision project that turns your webcam into a touchless, polyphonic piano. Built with Python, OpenCV, and MediaPipe.

## 🎥 Demo
https://github.com/G-Sham/Virtual-Air-Piano/blob/main/Screenshot%202025-11-22%20215146.png


## 🚀 Features
* **Hand Tracking:** Uses Google's MediaPipe to track the Index Finger tip in real-time.
* **Polyphony:** Supports playing chords (multiple notes at once) using Pygame's mixer.
* **Low Latency:** Optimized state-management logic ensures sound plays the instant a key is touched.
* **Visual Feedback:** Keys light up green upon contact.

## 🛠️ Tech Stack
* **Language:** Python 3.10+
* **Vision:** OpenCV (`cv2`), MediaPipe
* **Audio:** Pygame

## 📦 How to Run
1.  Clone this repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the application:
    ```bash
    python app.py
    ```
4.  **Controls:**
    * Show your hand to the camera.
    * Touch the virtual keys to play.
    * Press 'q' to quit.

## 📷 Setup
* Ensure your room is well-lit.

* If using a phone camera (DroidCam), update the camera index in `app.py` to `1`.
