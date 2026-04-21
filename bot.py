import telebot
import requests

TOKEN = "8674896136:AAGRzkVkVQJ0uIoGLfuB4e169jfE2SE22hw"
bot = telebot.TeleBot(TOKEN)

FLUENTD_URL = "http://127.0.0.1:8081/app.UserData"

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    user_data = {
        "UserId": message.from_user.id,
        "UserName": message.from_user.username,
        "Message": message.text
    }

    try:
        response = requests.post(FLUENTD_URL, json=user_data)
        print(f"Відправлено лог: {user_data}")
        print(f"Відповідь від сервера Fluentd: {response.status_code}")
    except Exception as e:
        print(f"Помилка з'єднання: {e}")

    bot.reply_to(message, "Лог успішно відправлено!")


print("Бот готовий! Напиши йому повідомлення...")
bot.infinity_polling()