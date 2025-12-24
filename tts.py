import pyttsx3

engine = pyttsx3.init()

def speak(text):
    """
    Windows Hindi TTS using system-installed voices
    (Microsoft Kalpana / Hemant if available)
    """
    engine.say(text)
    engine.runAndWait()