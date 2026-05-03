import datetime
import webbrowser
from datetime import date
import Gesture_Controller
from threading import Thread
import speech_recognition as sr
import pyttsx3
import time

chatbot = None
today = date.today()

r = sr.Recognizer()

engine = pyttsx3.init()
engine.setProperty('rate', 170)


def speak_async(msg):
    def run():
        engine.say(msg)
        engine.runAndWait()
    Thread(target=run, daemon=True).start()


def reply(msg):
    print("Proton:", msg)

    if chatbot:
        chatbot.addAppMsg(msg)

    speak_async(msg)


def respond(text, from_voice=False):
    print("COMMAND RECEIVED:", text)

    # 🔥 Show voice + typed text in UI
    if chatbot:
        chatbot.addUserMsg(text)

    if "hello" in text:
        reply("Hello! How can I help you?")

    elif "time" in text:
        reply("Current time is " + datetime.datetime.now().strftime("%H:%M:%S"))

    elif "date" in text:
        reply(today.strftime("%B %d, %Y"))

    elif "search" in text:
        query = text.replace("search", "")
        reply("Searching " + query)
        webbrowser.open(f"https://google.com/search?q={query}")

    elif "start" in text:
        reply("Starting gesture control")
        gc = Gesture_Controller.GestureController()
        Thread(target=gc.start, daemon=True).start()

    elif "stop" in text:
        Gesture_Controller.GestureController.gc_mode = 0
        reply("Gesture stopped")

    else:
        reply("I did not understand")


def listen_mic():
    print("🎤 Mic thread running...")

    while True:
        try:
            with sr.Microphone() as source:
                print("🎤 Speak clearly...")

                r.adjust_for_ambient_noise(source, duration=1)

                audio = r.listen(source, timeout=5, phrase_time_limit=5)

                text = r.recognize_google(audio, language='en-IN')
                text = text.lower().strip()

                print("🎤 FROM MIC:", text)

                respond(text, from_voice=True)

        except Exception as e:
            print("❌ Mic error:", e)

        time.sleep(0.5)


def run_proton(chatbot_instance):
    global chatbot
    chatbot = chatbot_instance

    print("✅ Proton started")

    time.sleep(10)  # wait UI

    reply("Hello! I am Proton 🤖")

    Thread(target=listen_mic, daemon=True).start()

    while True:
        if chatbot and not chatbot.userinputQueue.empty():
            text = chatbot.userinputQueue.get()
            print("FROM UI:", text)

            respond(text.lower(), from_voice=False)

        time.sleep(0.1)