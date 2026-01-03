import pyttsx3

engine = pyttsx3.init()


voices = engine.getProperty('voices')


for index, voice in enumerate(voices):
    print(f"{index}: {voice.name} - {voice.gender} - {voice.languages}")


engine.setProperty('voice', voices[1].id)  


engine.setProperty('rate', 160)  
engine.setProperty('volume', 1.0) 


engine.say("Hello! I am your assistant  kalai")
engine.runAndWait()
