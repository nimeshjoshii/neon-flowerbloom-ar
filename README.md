# Neon Bloom AR

A real-time Augmented Reality application built with Python, OpenCV, and MediaPipe that turns your webcam into a gesture-controlled canvas for glowing neon flowers.

## Overview

Instead of physical AR hardware, this project uses MediaPipe's hand-tracking model as a software "sensor." It detects both hands from a live webcam feed and maps finger gestures to interactive controls over procedurally rendered, glow-effect flowers — no image assets, everything is generated in real time with OpenCV.

## Features

- **Real-time hand tracking** — MediaPipe Hands detects 21 landmarks per hand with Left/Right classification.
- **3 distinct flower types** — Poppy, Peony, and Hibiscus, each with unique petal shape, layering, and neon color palette.
- **Left hand — Bloom/Switch control** — Pinch gesture (thumb-index distance) cycles between the 3 flower designs, with debounced cooldown to prevent rapid re-triggering.
- **Right hand — Grow control** — Thumb-index distance smoothly scales the currently selected flower's size in real time.
- **Neon glow rendering** — Petals are drawn as layered rotated ellipses, blurred and additively blended to create a soft bloom/halo effect.
- **Idle wind animation** — Subtle sine-wave-driven sway on the stem and petals even without active hand input.
- **Debug HUD** — Live on-screen panel showing Bloom, Grow, and Wind parameter values, plus tracked hand labels.

## Tech Stack

- Python
- OpenCV (`opencv-python`)
- MediaPipe (`mediapipe==0.10.14`)
- NumPy

## Setup

```bash
# Create and activate a virtual environment (Python 3.12 recommended)
py -3.12 -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

# Install dependencies
pip install opencv-python mediapipe==0.10.14 numpy

# Run the app
python main.py
```

## Controls

| Hand | Gesture | Action |
|------|---------|--------|
| Left | Pinch (thumb + index) | Cycle to next flower design |
| Right | Thumb-index distance | Scale flower size |

Press `q` to quit the application.

## Project Structure
