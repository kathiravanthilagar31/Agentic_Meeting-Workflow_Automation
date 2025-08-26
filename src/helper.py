import os
from dotenv import load_dotenv
import whisper
import google.generativeai as genai

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=API_KEY)

# === Transcription ===
def transcribe_audio(file):
    if hasattr(file, "read"):
        with open("temp_audio.mp3", "wb") as f:
            f.write(file.read())
        path = "temp_audio.mp3"
    else:
        path = file
    model = whisper.load_model("base")
    result = model.transcribe(path)
    return result["text"]

# === Read text file ===
def read_text_file(file):
    if hasattr(file, "read"):
        return file.read().decode("utf-8")
    else:
        with open(file, "r", encoding="utf-8") as f:
            return f.read()