import threading


class EmailThreading(threading.Thread):
    def __init__(self, message):
        super().__init__()
        self.message = message

    def run(self):
        self.message.send()
