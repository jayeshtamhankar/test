from serial.tools import list_ports

def list_serial_ports():
    return [
        {"device": p.device, "desc": p.description}
        for p in list_ports.comports()
    ]
