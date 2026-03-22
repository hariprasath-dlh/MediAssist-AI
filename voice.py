import speech_recognition as sr

def get_voice_input():
    """
    Tries to capture voice input.
    If PyAudio is missing, microphone fails, or speech is unclear,
    it falls back to text input automatically.
    """
    recognizer = sr.Recognizer()
    
    try:
        # Check if Microphone is accessible (will fail here if PyAudio is missing)
        with sr.Microphone() as source:
            print("Listening... Please speak now.")
            # Adjust for ambient noise briefly
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            # Listen with a timeout so it doesn't hang forever
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
        print("Processing voice...")
        text = recognizer.recognize_google(audio)
        return text
        
    except (AttributeError, OSError):
        # PyAudio not installed (AttributeError) or no mic found (OSError)
        print("\n[Warning] Voice not available (PyAudio not installed or microphone missing).")
        print("Switching to text input automatically...")
        return input("You (Text Fallback): ").strip()
        
    except sr.WaitTimeoutError:
        print("\n[Error] Listening timed out. Switching to text input automatically...")
        return input("You (Text Fallback): ").strip()
        
    except sr.UnknownValueError:
        print("\n[Error] Could not understand audio. Switching to text input automatically...")
        return input("You (Text Fallback): ").strip()
        
    except sr.RequestError as e:
        print(f"\n[Error] Request failed ({e}). Switching to text input automatically...")
        return input("You (Text Fallback): ").strip()
        
    except Exception as e:
        print(f"\n[Error] Unexpected error: {e}")
        print("Switching to text input automatically...")
        return input("You (Text Fallback): ").strip()

# Test function block validation
if __name__ == "__main__":
    print("Testing get_voice_input()...")
    result = get_voice_input()
    print(f"Final Input Captured: {result}")