import serial

ser = serial.Serial("COM4", 115200, timeout=1)

print("AI MONITOR 接続完了")
print("SUCCESS / ERROR / WAITING / PROCESSING")
print("送信する文字を入力してください")
print("-------------------------")

try:
    while True:
        message = input("送信：")

        ser.write((message + "\n").encode("utf-8"))

except KeyboardInterrupt:
    print("終了します")

finally:
    ser.close()
