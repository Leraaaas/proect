import requests
from asgiref.timeout import timeout
from django.conf import settings

def send_telegram_message(chat_id, text):
    url = f'https://api.telegram.org/bot{settings.TELEGRAM_TOKEN}/sendMessage'
    requests.post(url, data={
        'chat_id': chat_id,
        'text': text})

