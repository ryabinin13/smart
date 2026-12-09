from langchain_core.tools import tool
import serial
from langchain_core.tools import tool


from arduino import get_arduino


@tool
def light_on() -> bool:
    """
        Включает светодиод на Arduino.
    """

    try:
        get_arduino().write(b"1")
        return "Светодиод: включён"
    except serial.SerialException as e:
        return f"Ошибка порта: {e}"
    

@tool
def light_off() -> bool:
    """
        Выключает светодиод на Arduino.
    """

    try:
        get_arduino().write(b"0")
        return "Светодиод: выключен"
    except serial.SerialException as e:
        return f"Ошибка порта: {e}"


tools = [light_on, light_off]
