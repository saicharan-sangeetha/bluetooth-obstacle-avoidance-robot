"""A hardware-independent model of mode selection, not motor firmware."""
from enum import Enum


class Mode(Enum):
    AUTO = "auto"
    MANUAL = "manual"


def decide(mode, blocked, command=None):
    """Return one action for the current sample. Never latch a phone command."""
    if mode is Mode.MANUAL:
        if command in ("forward", "left", "right", "stop"):
            return command
        return "stop"
    if mode is Mode.AUTO:
        if blocked is True:
            return "turn"
        if blocked is False:
            return "forward"
    return "stop"
