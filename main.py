import os
import requests
import time

TOKEN = os.environ["BOT_TOKEN"]import os
import requests
import time

TOKEN = os.environ["BOT_TOKEN"]import os
import requests
import time

TOKEN = os.environ["BOT_TOKEN"]
URL = f"https://api.telegram.org/bot{TOKEN}/"

def send(chat, text, keyboard=None):
    data = {"chat_id": chat, "text": text}
    if keyboard:
        data["reply_markup"] = keyboard
    requests.post(URL + "sendMessage", json=data)

offset = 0

print("NEON QUEST запущен!")

while True:
    try:
        updates = requests.get(
            URL + "getUpdates",
            params={"offset": offset, "timeout": 20}
        ).json()

        for update in updates.get("result", []):
            offset = update["update_id"] + 1
            msg = update.get("message")

            if not msg:
                continue

            chat = msg["chat"]["id"]
            text = msg.get("text", "")

            if text == "/start":
                keyboard = {
                    "keyboard": [
                        ["🎮 Играть", "👤 Профиль"],
                        ["📜 Квесты", "🏆 Топ"]
                    ],
                    "resize_keyboard": True
                }
                send(chat, "⚡ Добро пожаловать в NEON QUEST!", keyboard)

            elif text == "🎮 Играть":
                send(chat, "🌆 Ты прибыл в Неоновый город!")

            elif text == "👤 Профиль":
                send(chat, "👤 Уровень: 1\n🪙 Монеты: 100")

            elif text == "📜 Квесты":
                send(chat, "📜 Первый квест: исследуй город!")

            elif text == "🏆 Топ":
                send(chat, "🏆 Таблица лидеров скоро появится!")

    except Exception as e:
        print("Ошибка:", e)
        time.sleep(3)
