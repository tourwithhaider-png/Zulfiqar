import speech_recognition as sr
import pyttsx3
import subprocess
import pywhatkit
import datetime
import time

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, 0.5)
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio).lower()
        print("Heard:", command)
        return command
    except:
        return ""

def open_site(url):
    subprocess.run(["cmd", "/c", "start", "", url], shell=True)

# ---------------- START ----------------

speak("Jarvis is ready. Say Jarvis to activate.")

while True:
    wake = listen()

    if "jarvis" in wake:
        speak("Yes sir, I am listening")

        command = listen()

        if "google" in command:
            speak("Opening Google")
            open_site("https://www.google.com")

        elif "facebook" in command:
            speak("Opening Facebook")
            open_site("https://www.facebook.com")

        elif "youtube" in command:
            speak("Opening YouTube")
            open_site("https://www.youtube.com")

        elif "send whatsapp" in command:
            speak("Please type number in terminal")

            number = input("Enter number (+923001234567): ").strip()
            message = input("Enter message: ").strip()

            now = datetime.datetime.now()
            hour = now.hour
            minute = now.minute + 2

            if minute >= 60:
                minute -= 60
                hour = (hour + 1) % 24

            speak("Sending WhatsApp message, do not touch keyboard")

            pywhatkit.sendwhatmsg(
                phone_no=number,
                message=message,
                time_hour=hour,
                time_min=minute,
                wait_time=30,
                tab_close=True
            )

            speak("Message scheduled successfully")

        elif "whatsapp" in command:
            speak("Opening WhatsApp Web")
            open_site("https://web.whatsapp.com")

        elif "exit" in command or "stop" in command:
            speak("Goodbye sir")
            break

        else:
            speak("Sorry sir, I did not understand")






















