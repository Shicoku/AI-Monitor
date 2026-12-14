import threading

import serial

PORT = "COM4"
BAUDRATE = 115200

ser = serial.Serial(PORT, BAUDRATE, timeout=1)
print("AI MONITOR connected!")


def receive():
    while ser.is_open:
        try:
            if ser.in_waiting:
                message = ser.readline().decode("utf-8", errors="ignore").strip()

                if message:
                    print("M5Stick:", message)

            else:
                threading.Event().wait(0.05)

        except Exception as e:
            print("Receive error:", e)
            break


threading.Thread(target=receive, daemon=True).start()

try:
    while True:
        print("\n--- AI MONITOR TEST ---")
        print("1: IDLE")
        print("2: PROCESSING")
        print("3: SUCCESS")
        print("4: ERROR")
        print("5: APPROVAL REQUEST")
        print("0: EXIT")

        choice = input("Select: ")

        match choice:
            case "1":
                ser.write(b"STATE|IDLE\n")

            case "2":
                ser.write(b"STATE|PROCESSING\n")

            case "3":
                ser.write(b"STATE|SUCCESS\n")

            case "4":
                ser.write(b"STATE|ERROR\n")

            case "5":
                ser.write(b"REQUEST|001|Allow this operation?\n")

            case "0":
                break

            case _:
                print("Invalid choice")

except KeyboardInterrupt:
    pass

finally:
    ser.close()
    print("Bluetooth disconnected")
