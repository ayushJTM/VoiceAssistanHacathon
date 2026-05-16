import os
import pyttsx3
from google import genai

# File paths as required
CSV_FILE = "assistant_logs.csv"
TASKS_FILE = "tasks.csv"
NOTES_FILE = "notes.txt"

# Initialize Text-to-Speech Engine
try:
    tts_engine = pyttsx3.init()
    tts_engine.setProperty('rate', 175)  # Speech pacing
    print("Ensuring TTS has been setup...")
except Exception as e:
    print(f"[Config Error] TTS Engine failed to initialize: {e}")
    tts_engine = None

# Initialize Gemini Client
try:
    # Validate GEMINI_API_KEY is present before attempting connection
    if not os.getenv("GEMINI_API_KEY"):
        raise EnvironmentError("GEMINI_API_KEY environment variable is not set.")
    client = genai.Client()
    print("Ensuring Gemini Client has been setup...")
except Exception as e:
    print(f"[Config Warning] Gemini Client setup failed: {e}. AI features will fallback.")
    client = None