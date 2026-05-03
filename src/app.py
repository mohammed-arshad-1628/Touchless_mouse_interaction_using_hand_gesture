import eel
import threading
from queue import Queue
import os

eel.init(os.path.join(os.path.dirname(__file__), "web"))


class ChatBot:
    userinputQueue = Queue()

    @staticmethod
    @eel.expose
    def getUserInput(msg):
        print("User:", msg)
        ChatBot.userinputQueue.put(msg)

    @staticmethod
    def addUserMsg(msg):
        eel.addUserMsg(msg)

    @staticmethod
    def addAppMsg(msg):
        print("Sending to UI:", msg)
        eel.addAppMsg(msg)


def start_proton():
    import Proton
    Proton.run_proton(ChatBot)


if __name__ == "__main__":
    print("🚀 Starting App...")

    threading.Thread(target=start_proton, daemon=True).start()

    eel.start("index.html", host="localhost", port=8000, mode="default")