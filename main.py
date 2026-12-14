import asyncio
import subprocess

import serial
from serial.tools import list_ports
from winrt.windows.ui.notifications import NotificationKinds
from winrt.windows.ui.notifications.management import (
    UserNotificationListener,
    UserNotificationListenerAccessStatus,
)

BLUETOOTH_ADDRESS = "004B12A716FA"


def find():
    for port in list_ports.comports():
        if BLUETOOTH_ADDRESS in (port.hwid or "").upper():
            return port.device

    return None


def open_chatgpt():
    subprocess.Popen(
        [
            "powershell.exe",
            "-NoProfile",
            "-Command",
            r"""
        $app = Get-StartApps |
            Where-Object { $_.Name -eq 'ChatGPT' } |
            Select-Object -First 1

        if ($app) {
            Start-Process explorer.exe "shell:AppsFolder\$($app.AppID)"
        }
        """,
        ]
    )


async def send(ser, message):
    await asyncio.to_thread(
        ser.write,
        (message + "\n").encode("utf-8"),
    )


async def read(ser):
    while True:
        data = await asyncio.to_thread(ser.readline)
        cmd = data.decode("utf-8", errors="ignore").strip()

        if not cmd:
            continue

        print(f"[RX] {cmd}")

        match cmd:
            case "open":
                open_chatgpt()


async def write(ser):
    while True:
        message = await asyncio.to_thread(input)
        await send(ser, message)


async def monitor(ser):
    listener = UserNotificationListener.current
    status = await listener.request_access_async()

    if status != UserNotificationListenerAccessStatus.ALLOWED:
        print("通知へのアクセスが拒否されました")
        return

    # 起動前の通知は除外する
    notifications = await listener.get_notifications_async(NotificationKinds.TOAST)

    seen = {n.id for n in notifications}

    print("通知の監視を開始しました")

    while True:
        notifications = await listener.get_notifications_async(NotificationKinds.TOAST)

        for notification in notifications:
            if notification.id in seen:
                continue

            seen.add(notification.id)

            app = notification.app_info.display_info.display_name

            binding = notification.notification.visual.get_binding("ToastGeneric")

            if binding is None:
                continue

            message = " ".join(element.text for element in binding.get_text_elements())

            print(f"[{app}] {message}")

            if "chatgpt" in app.lower():
                await send(ser, "NOTIFY")

        await asyncio.sleep(1)


async def main():
    port = find()

    if port is None:
        print("Bluetooth device not found")
        return

    print(f"Connecting to {port}...")

    try:
        with serial.Serial(port, 115200, timeout=1) as ser:
            print("Bluetooth connected")

            await send(ser, "CONNECTED")

            await asyncio.gather(
                read(ser),
                write(ser),
                monitor(ser),
            )

    except serial.SerialException as e:
        print(f"Bluetooth error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
