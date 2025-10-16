# emergency_detect_google.py
# ---------------------------------------------
# Install the required packages first:
#   pip install SpeechRecognition PyAudio pyttsx3
# If PyAudio fails on Windows:
#   pip install pipwin
#   pipwin install pyaudio
# ---------------------------------------------

import speech_recognition as sr
import sounddevice
import pyttsx3
import time

# List of emergency keywords
KEYWORDS = [
    "help",
    "save me",
    "emergency",
    "please help",
    "i need help",
    "help me",
    "call 911",
    "call an ambulance"
]

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty("rate", 150)

def say(text):
    """Speak out loud"""
    engine.say(text)
    engine.runAndWait()

def contains_keyword(text):
    if not text:
        return False
    t = text.lower()
    print(f"[DEBUG] Recognized text: {t}")  # for troubleshooting

    trigger_words = ["help", "save", "emergency", "rescue"]
    for word in trigger_words:
        if word in t:
            return True
    return False

def main():
    """Main loop to listen and detect emergency keywords"""
    r = sr.Recognizer()
    mic = sr.Microphone()

    print("Calibrating microphone for ambient noise... (stay quiet for 2 seconds)")
    with mic as source:
        r.adjust_for_ambient_noise(source, duration=2)
    print("✅ Calibration complete.")
    print("🎤 Listening... (say something, Ctrl+C to stop)")

    while True:
        try:
            with mic as source:
                audio = r.listen(source, phrase_time_limit=6)

            try:
                # Use Google Speech Recognition (requires internet)
                text = r.recognize_google(audio)
                print(f"You said: {text}")
            except sr.UnknownValueError:
                # Speech was unintelligible
                continue
            except sr.RequestError as e:
                print(f"API error: {e}")
                continue

            if contains_keyword(text):
                msg = "Emergency detected!"
                print(f"\n🚨 {msg} 🚨\n")
                say(msg)
                timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
                print(f"[{timestamp}] Detected phrase: '{text}'")
                # Prevent double-trigger from same phrase
                time.sleep(2.0)

        except KeyboardInterrupt:
            print("\n👋 Exiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue

# ✅ Ensures the main() runs when file executed directly
if __name__ == "__main__":
    main()
