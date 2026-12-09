import time
import atexit
import time
import serial


_arduino: serial.Serial | None = None

def get_arduino() -> serial.Serial:

    global _arduino 
    if _arduino is None or not _arduino.is_open:

        _arduino = serial.Serial("/dev/ttyUSB0", 9600, timeout=1, dsrdtr=True)

    return _arduino


def close_arduino() -> None:
    global _arduino
    if _arduino is not None and _arduino.is_open:
        _arduino.close()
    _arduino = None


atexit.register(close_arduino)



def check_state():
    return get_arduino().readline()

