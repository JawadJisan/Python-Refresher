"""Exercise 2 · Template method"""

from abc import ABC, abstractmethod


class Notifier(ABC):
    def __init__(self):
        self.outbox = []

    @abstractmethod
    def format(self, message): ...

    @abstractmethod
    def deliver(self, text): ...

    def send(self, message):
        return "sent" if self.deliver(self.format(message)) else "failed"


class EmailNotifier(Notifier):
    def format(self, message):
        return f"Subject: Notice\n\n{message}"

    def deliver(self, text):
        self.outbox.append(text)
        return True


class SmsNotifier(Notifier):
    def format(self, message):
        return message[:20]

    def deliver(self, text):
        if not text:
            return False
        self.outbox.append(text)
        return True
