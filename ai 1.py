import pygame  # type: ignore
import speech_recognition as sr # type: ignore
import pyttsx3 # type: ignore
import threading


pygame.init()
WIDTH, HEIGHT = 1000,1000
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Voice-Activated Animation")

engine = pyttsx3.init()


emoji = pygame.font.SysFont('Arial', 100).render('😃', True, (255, 255, 255))
emoji_rect = emoji.get_rect(center=(WIDTH//2, HEIGHT//2))

recognizer = sr.Recognizer()


def listen_and_respond():
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"You said: {command}")
        if "hello" in command:
            speak("Hello! Here's a smile for you.")
            animate_smile()
        elif "bye" in command:
            speak("Goodbye!")
            pygame.quit()
            exit()
        else:
            speak("I didn't understand that. Try saying hello.")
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
    except sr.RequestError:
        speak("Speech service is down.")


def speak(text):
    engine.say(text)
    engine.runAndWait()


def animate_smile():
    for i in range(30):
        win.fill((0, 0, 0))
        emoji_rect.y = HEIGHT//2 + int(20 * pygame.math.sin(i / 3))
        win.blit(emoji, emoji_rect)
        pygame.display.update()
        pygame.time.delay(50)

def main():
    running = True
    while running:
        win.fill((0, 0, 0))
        win.blit(emoji, emoji_rect)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Trigger voice input with spacebar
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                threading.Thread(target=listen_and_respond).start()

    pygame.quit()

if __name__ == "__main__":
    speak("Press spacebar and talk to me!")
    main()
