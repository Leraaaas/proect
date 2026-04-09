import requests
import time
from django.conf import settings

from users.models import User
def get_updates(offset=None):
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_TOKEN}/getUpdates"
    params = {"timeout": 15,
              "offset": offset}
    response = requests.get(url, params=params)
    return response.json()

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": chat_id,
        "text": text}
        )

def handle_update(update):
    print("UPDATE: ", update)

    message = update.get("message")
    if not message:
        return

    chat_id= message["chat"]["id"]
    text = message.get("text")

    print("TEXT: ", text)
    if text and text.startswith("/start"):
        send_message(chat_id,"отправь почту для привязки")
        return


    if "@" in text:
        try:
            user = User.objects.get(email=text)
            user.telegram_chat_id = str(chat_id)
            user.save()

            send_message(chat_id, "Аккаунт успешно")
        except User.DoesNotExist:
            send_message(chat_id, "Аккаунт не найден")

def run_bor():
    print("bot zapyshen----")
    offset= None

    while True:
        data=get_updates(offset)

        for update in data.get("result", []):
            offset = update["update_id"] +1
            handle_update(update)

        time.sleep(1)

