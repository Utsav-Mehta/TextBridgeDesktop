import pyttsx3
import threading

def speak(text):
    """
    Speaks the given text using pyttsx3.
    This function should be called from a thread to avoid blocking the UI,
    although pyttsx3.runAndWait() is blocking, so the caller should handle threading.
    """
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")

def speak_threaded(text):
    """
    Helper to run speak in a separate thread.
    """
    threading.Thread(target=speak, args=(text,)).start()
