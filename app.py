import speech_recognition as sr
import pyautogui
import time

def main():
    r = sr.Recognizer()
    mic = sr.Microphone()

    print("🎙️ Listening for 'pull' (also reacts to 'pool', 'poul')...")

    with mic as source:
        r.adjust_for_ambient_noise(source)
        print("✅ Ready!")

        while True:
            try:
                audio = r.listen(source, timeout=None, phrase_time_limit=2)
                text = r.recognize_google(audio, language="en-US").lower()
                print(f"Heard: {text}")

                # Add variants here
                variants = ["pull", "pool", "poul", "poo", "full"]
                if any(word in text for word in variants):
                    print("🎯 Detected 'pull' sound! Right-clicking...")
                    pyautogui.click(button="right")

            except sr.UnknownValueError:
                pass
            except sr.RequestError:
                print("⚠️ Speech recognition offline or slow.")
                time.sleep(2)
            except KeyboardInterrupt:
                print("🛑 Stopped.")
                break

if __name__ == "__main__":
    main()
