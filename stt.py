import whisper
import sounddevice as sd
from scipy.io.wavfile import write
import os
import numpy as np
import uuid
import time

# Load model once
model = whisper.load_model("small")

# Windows: auto-select mic
sd.default.device = None


def speech_to_text():
    try:
        fs = 16000
        duration = 6

        print("🎙️ रिकॉर्डिंग शुरू... कृपया बोलें")

        audio = sd.rec(
            int(duration * fs),
            samplerate=fs,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        audio = np.squeeze(audio)

        max_val = np.max(np.abs(audio))
        mean_val = np.mean(np.abs(audio))

        print(f"🔊 Max: {max_val} Mean: {int(mean_val)}")

        # Windows-safe silence detection
        if max_val < 400 or mean_val < 80:
            print("⚠️ वास्तविक आवाज़ नहीं मिली (silence/background noise)")
            return None

        # ✅ UNIQUE filename (CRITICAL FIX)
        filename = f"whisper_input_{uuid.uuid4().hex}.wav"

        write(filename, fs, audio)

        # ⏳ Give Windows time to release file handle
        time.sleep(0.3)

        result = model.transcribe(
            filename,
            language="hi",
            task="transcribe"
        )

        text = result["text"].strip()
        print("📝 सुना गया:", text)

        # ❌ DO NOT delete immediately on Windows
        # os.remove(filename)

        return text if text else None

    except Exception as e:
        print("STT Error:", e)
        return None