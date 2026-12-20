"""Exercise 2 · Template method

`Notifier` is an ABC with:

    @abstractmethod format(self, message)   -> the text for this channel
    @abstractmethod deliver(self, text)     -> returns True on success
    send(self, message)  (concrete) -> calls format, then deliver, and returns
                         "sent" or "failed"

Implement two channels:

    EmailNotifier.format -> "Subject: Notice\n\n<message>"
    SmsNotifier.format   -> the message cut to 20 characters
    both deliver() by appending the text to self.outbox and returning True,
    except SmsNotifier.deliver returns False for an empty text.
"""

from abc import ABC, abstractmethod


class Notifier(ABC):
    def __init__(self):
        self.outbox = []

    # TODO: abstract format + deliver, concrete send


class EmailNotifier(Notifier):
    pass  # TODO


class SmsNotifier(Notifier):
    pass  # TODO
