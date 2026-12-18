# MoodMuse

MoodMuse is an AI-powered music recommendation system that uses real-time facial emotion detection via webcam to suggest mood-aligned music. Built with Python, DeepFace, and OpenCV, it classifies emotions like Happy, Sad, Angry, and Neutral by processing facial features. The system then maps these emotions to relevant music tracks using the YouTube Data API, delivering personalized suggestions through an interactive Flask web interface. NumPy and Pandas support backend data processing, with planned future enhancements involving emotion-based user behavior analytics and reinforcement learning for adaptive recommendations.

---

## Getting Started

### 1. Prerequisites
- Python 3.10
- Webcam (with permission granted for Terminal / IDE)

### 2. Environment Setup
The virtual environment has been created under `venv/`. To activate it:

```bash
# macOS / Linux
source venv/bin/activate
```

If you need to install or update dependencies:
```bash
pip install -r requirements.txt
```

### 3. Run the Application
Start the Flask development server:

```bash
python run.py
```

Then open your browser and navigate to:
**[http://127.0.0.1:5000](http://127.0.0.1:5000)**

### 4. Optional: YouTube Data API Key
You can configure a custom YouTube Data API v3 key by exporting an environment variable before running:
```bash
export YOUTUBE_API_KEY="your-api-key-here"
```
*(If no API key is set, MoodMuse will automatically fall back to opening direct YouTube music search in your default browser).*

---

## Project Structure
```text
MoodMuse/
├── app/
│   ├── __init__.py
│   ├── app.py                # Flask routes & video streaming
│   ├── emotion_detector.py   # DeepFace emotion recognition
│   ├── music_generator.py    # Emotion to query mapping
│   ├── youtube_search.py     # YouTube search integration
│   └── templates/
│       └── index.html        # Interactive web UI
├── run.py                    # Application entrypoint
├── requirements.txt          # Python dependencies
├── .gitignore
└── README.md
```
