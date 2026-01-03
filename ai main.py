import speech_recognition as sr
import pyttsx3


recognizer = sr.Recognizer()
tts_engine = pyttsx3.init()

def speak(text):
    tts_engine.say(text)
    tts_engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source) 
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I did not catch that.")
        return ""
    except sr.RequestError:
        print("Speech service unavailable.")
        return ""

def main():
    speak("Hello! How can I assist you today?")
    while True:
        command = listen()

        if "hello" in command:
            speak("Hello there!")
        elif "how are you" in command:
            speak("I'm fine, thank you.")
        elif "stop" in command or "exit" in command or "bye" in command or"stop out" in command:
            speak("Goodbye bab!")
            break
        elif command:
            speak("if You said:{command}")
        else:
            speak("Please say something.")

if __name__ == "__main__":
    main()
