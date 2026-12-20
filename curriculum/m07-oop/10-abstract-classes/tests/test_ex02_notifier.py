import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_notifier")


def test_abstract():
    with pytest.raises(TypeError):
        ex.Notifier()


def test_email():
    n = ex.EmailNotifier()
    assert n.send("Class at 5pm") == "sent"
    assert n.outbox == ["Subject: Notice\n\nClass at 5pm"]


def test_sms_truncates_and_fails_empty():
    n = ex.SmsNotifier()
    assert n.send("This message is far too long for SMS") == "sent"
    assert n.outbox == ["This message is far "]
    assert n.send("") == "failed"
