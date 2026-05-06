import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def wish():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your assistant. How can I help you?")

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        print("Recognizing..")
        command = r.recognize_google(audio, language='en-us')
        print(f"You said: {command}")
        return command.lower()
    except:
        print("Sorry, I did not catch that. Please say it again.")
        return "none"
    
if __name__ == "__main__":
    wish()
    while True:
        cmd = listen()

        if 'time' in cmd:
            t = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {t}")

        elif 'date' in cmd:
            d = datetime.datetime.now().strftime("%Y-%m-%d")
            speak(f"Today's date is {d}")

        elif 'google' in cmd:
            speak("Opening google")
            webbrowser.open("https://www.google.com")

        elif 'youtube' in cmd:
            speak("Opening Youtube")
            webbrowser.open("https://www.youtube.com")

        elif 'exit' in cmd or 'quit' in cmd:
            speak("Goodbye!")
            break

        elif cmd != "none":
            speak("Sorry, I don't understand that command.")