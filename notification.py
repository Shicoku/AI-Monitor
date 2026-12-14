import asyncio

from winrt.windows.ui import notifications
from winrt.windows.ui.notifications import Notification, NotificationKinds
from winrt.windows.ui.notifications.management import (
    UserNotificationListener,
    UserNotificationListenerAccessStatus,
)


async def main():
    listener = UserNotificationListener.current
    status = await listener.request_access_async()

    if status != UserNotificationListenerAccessStatus.ALLOWED:
        print("通知へのアクセスが許可されていません")
        return

    print("通知の監視を開始しました")

    seen = set()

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

            message = "\n".join(element.text for element in binding.get_text_elements())

            print(f"[{app}]")
            print(message)
            print("------------")

        await asyncio.sleep(1)


asyncio.run(main())
