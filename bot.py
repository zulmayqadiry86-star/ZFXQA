import os
import time
import requests

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing")

URL = f"https://api.telegram.org/bot{TOKEN}/"

offset = 0

print("ZFXQA BOT STARTED")

while True:
    try:
        response = requests.get(
            URL + "getUpdates",
            params={"offset": offset, "timeout": 30},
            timeout=35
        ).json()

        for update in response.get("result", []):
            offset = update["update_id"] + 1
            message = update.get("message", {})
            chat_id = message.get("chat", {}).get("id")
            text = message.get("text", "")

            if not chat_id:
                continue

            if text == "/start":
                reply = "Welcome to ZFXQA! خوش آمدید ❤️"

            elif text == "/analysis":
                reply = "تحلیل طلا به‌زودی فعال می‌شود."

            elif text == "/learn":
                reply = "آموزش فارکس ZFXQA به‌زودی فعال می‌شود."

            elif text == "/risk":
                reply = "همیشه مدیریت ریسک را رعایت کنید."

            else:
                reply = "برای شروع /start را بفرستید."

            requests.post(
                URL + "sendMessage",
                json={"chat_id": chat_id, "text": reply},
                timeout=15
            )

    except Exception as error:
        print(error)
        time.sleep(5)
