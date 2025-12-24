from voice.stt import speech_to_text
from agent.core import run_agent
from voice.tts import speak
import warnings
warnings.filterwarnings("ignore")


def main():
    silence_count = 0
    MAX_SILENCE = 2  # end conversation after 2 silent turns

    # Greeting
    opening = "नमस्ते! मैं सरकारी योजनाओं के लिए आपकी सहायता कर सकता हूँ।"
    print("🤖 Agent:", opening)
    speak(opening)

    while True:
        print("🎙️ बोलिए...")
        user_text = speech_to_text()

        # ---------------- HANDLE SILENCE ----------------
        if not user_text:
            silence_count += 1

            if silence_count >= MAX_SILENCE:
                closing = (
                    "लगता है अभी कोई प्रतिक्रिया नहीं है। "
                    "अगर आपको भविष्य में सहायता चाहिए, तो आप मुझसे फिर बात कर सकते हैं। धन्यवाद।"
                )
                print("🤖 Agent:", closing)
                speak(closing)
                break

            retry = "मुझे ठीक से समझ नहीं आया। कृपया दोबारा स्पष्ट बोलें।"
            print("🤖 Agent:", retry)
            speak(retry)
            continue

        # Reset silence counter on valid input
        silence_count = 0

        # ---------------- CORE AGENT ----------------
        response = run_agent(user_text)

        print("🤖 Agent:", response)
        speak(response)


if __name__ == "__main__":
    main()
