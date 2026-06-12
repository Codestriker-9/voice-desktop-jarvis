import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os

# Initialize voice & speech recognition
recognizer = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Use female voice (change to 0 for male)

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def greet_user():
    speak("Hi Sir, this is Jarvis, your assistant. I am here to help you.")

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Sorry, I'm having trouble connecting.")
        return ""

# Greet when program starts
greet_user()

# Main loop
while True:
    command = listen()

    if 'hello' in command:
        speak("Hello Sir. How can I assist you?")
    
    elif 'your name' in command:
        speak("I am Jarvis, your personal assistant.")

    elif 'time' in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_now}")

    elif 'date' in command:
        date_today = datetime.datetime.now().strftime("%A, %B %d")
        speak(f"Today is {date_today}")

    elif 'open notepad' in command:
        os.system("notepad")

    elif 'open youtube' in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")

    elif 'play' in command and 'on youtube' in command:
        speak("Tell me what to play on YouTube.")
        song = listen()
        if song:
            query = song.replace(" ", "+")
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
            speak(f"Here are the results for {song} on YouTube.")
        else:
            speak("I didn't get the song name.")

    elif 'wikipedia' in command:
        speak("What should I search on Wikipedia?")
        topic = listen()
        try:
            result = wikipedia.summary(topic, sentences=2)
            speak(result)
        except:
            speak("Sorry, I couldn't find anything.")

    elif 'play music' in command:
        music_dir = "C:\\Users\\YourName\\Music"  # Replace with your actual path
        songs = os.listdir(music_dir)
        if songs:
            os.startfile(os.path.join(music_dir, songs[0]))
        else:
            speak("No music found in your folder.")

    elif 'exit' in command or 'stop' in command:
        speak("Goodbye Sir. Shutting down.")
        break

    else:
        speak("Sorry, I don’t understand that yet.")