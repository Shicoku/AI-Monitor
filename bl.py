import serial

ser = serial.Serial("COM4", 115200, timeout=1)

print("接続中")
print("--------")

try:
    while True:
        if ser.in_waiting:
            message = ser.readline().decode("utf-8", errors="ignore").strip()

            if message:
                print("受信", message)
except KeyboardInterrupt:
    print("終了します")

finally:
    ser.close()
