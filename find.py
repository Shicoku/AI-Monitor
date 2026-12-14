import serial
from serial.tools import list_ports

BLUETOOTH_ADDRESS = "004B12A716FA"


def find_port():
    for port in list_ports.comports():
        if BLUETOOTH_ADDRESS in port.hwid.upper():
            return port.device

    return None


port = find_port()

if port is None:
    print("AI-Monitorが見つかりません")
    exit(1)

print(f"AI-Monitor found: {port}")

ser = serial.Serial(port, 115200, timeout=1)

print("Bluetooth connected")

ser.write(b"CONNECTED\n")

while True:
    if ser.in_waiting:
        message = ser.readline().decode().strip()
        print(f"Received: {message}")
