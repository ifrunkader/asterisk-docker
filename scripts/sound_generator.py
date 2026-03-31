# greeting_generator_single.py

from gtts import gTTS
import subprocess
import os


GREETING_TEXT = "Hello there! Welcome to the Call. This is a echo call where you will hear your own voice."
OUTPUT_DIR = "../sounds"
TARGET_SAMPLE_RATE = 8000  # Asterisk-friendly
TARGET_CHANNELS = 1        # mono

os.makedirs(OUTPUT_DIR, exist_ok=True)

filename_base = "greeting"
temp_mp3 = os.path.join(OUTPUT_DIR, f"{filename_base}.mp3")
final_wav = os.path.join(OUTPUT_DIR, f"{filename_base}.wav")

# --- Step 1: Create natural TTS in MP3 ---
tts = gTTS(text=GREETING_TEXT, lang='en')
tts.save(temp_mp3)
print(f"[INFO] Created MP3: {temp_mp3}")

# --- Step 2: Convert MP3 to WAV (Asterisk-friendly) ---
subprocess.run([
    "ffmpeg", "-y", "-i", temp_mp3,
    "-ar", str(TARGET_SAMPLE_RATE),
    "-ac", str(TARGET_CHANNELS),
    "-c:a", "pcm_s16le",  # <-- force signed 16-bit PCM
    final_wav
], check=True)

# --- Step 3: Remove temp MP3 ---
os.remove(temp_mp3)
print(f"[INFO] Removed temporary MP3: {temp_mp3}")

print("[DONE] Greeting generated and ready for Asterisk!")