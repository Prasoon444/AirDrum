# 🥁 AirDrum - Gesture Controlled Virtual Drum Kit

AirDrum is a computer vision-based virtual drum kit built using **Python**, **OpenCV**, **MediaPipe**, and **Pygame**.

The application tracks hand movements in real time through a webcam and allows users to play different drum instruments in the air using hand gestures. By detecting forward hand strikes using MediaPipe's depth information, AirDrum creates an immersive touchless drumming experience.

---

# 🎬 Demo

## 🥁 AirDrum in Action

![AirDrum Demo](assets/demo.gif)


---

# ✨ Features

- Real-time hand tracking using MediaPipe
- Touchless drum playing using hand gestures
- Depth-based hit detection
- Four virtual drum instruments:
  - Snare Drum
  - Hi-Hat
  - Cymbal
  - Bass Drum (Kick)
- Visual feedback when an instrument is hit
- Support for two-hand interaction
- Full-screen immersive interface
- Works with a standard webcam

---

# 🛠 Technologies Used

- Python
- OpenCV
- MediaPipe
- Pygame

---

# 🎯 How It Works

The screen is divided into four quadrants.

| Region | Instrument |
|----------|----------|
| Top Left | Hi-Hat |
| Top Right | Bass Drum |
| Bottom Left | Cymbal |
| Bottom Right | Snare Drum |

The system tracks the tip of the index fingers and monitors depth changes (`z-axis`) provided by MediaPipe.

When a rapid forward movement is detected inside a drum zone, the corresponding drum sound is played.

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Prasoon444/AirDrum.git
cd AirDrum
```

Install dependencies:

```bash
pip install opencv-python mediapipe pygame
```

---

# ▶️ Run the Application

```bash
python AirDrum.py
```

Ensure your webcam is connected and enabled.

---

# 🎮 Controls

| Key | Action |
|------|--------|
| Q | Quit Application |

---

# 📁 Project Structure

```text
AirDrum/
│
├── AirDrum.py
│
├── snare.wav
├── cymbal.wav
├── kick.wav
├── hihat.wav
│
├── snare.png
├── cymbal.png
├── kick.png
├── hihat.png
│
├── assets/
│   └── demo.gif
│
└── README.md
```

---

# 🔮 Future Improvements

Possible future upgrades:

- Adjustable drum sensitivity
- Additional drum instruments
- Custom drum kits
- MIDI output support
- Drum recording and playback

---

# 💡 Applications

- Gesture-based Human Computer Interaction
- Computer Vision demonstrations
- Interactive entertainment
- Educational projects
- Music technology experiments

---

# 👨‍💻 Author

**Prasoon Mishra**

Computer Vision & Python Developer

---

# 📜 License

This project is licensed under the MIT License.