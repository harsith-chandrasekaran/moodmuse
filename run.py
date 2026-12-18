# run.py
import sys
from pathlib import Path

# Ensure project root is in sys.path
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app.app import create_app

app = create_app()

if __name__ == "__main__":
    print("✨ Starting MoodMuse server at http://127.0.0.1:5000")
    app.run(debug=True)
