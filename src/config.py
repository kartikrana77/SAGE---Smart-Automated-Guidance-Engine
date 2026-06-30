import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
    NEWS_API_KEY = os.getenv("NEWS_API_KEY")

    TTS_VOICE = "en-US-AriaNeural"
    SAMPLE_RATE = 16000
    IDLE_TIMEOUT = 20

    OLLAMA_MODEL = "gemma3:1b"

    DATA_DIR = 'data'
    HISTORY_FILE = os.path.join("data", "history.txt")
    CONV_HISTORY_FILE = os.path.join("data", "conversation_history.txt")