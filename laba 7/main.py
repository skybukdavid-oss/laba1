# Імпортуємо вбудований модуль os для отримання змінних середовища
import os
# Імпортуємо Path для визначення точного шляху до файлу .env
from pathlib import Path

# Імпортуємо бібліотеку pyTelegramBotAPI для роботи з Telegram API
import telebot
# Імпортуємо функцію load_dotenv для зчитування даних із файлу .env
from dotenv import load_dotenv

# Завантажуємо змінні з файлу .env, який лежить в одній папці з main.py
load_dotenv(Path(file).with_name(".env"))

# Зчитуємо секретний токен бота за назвою змінної BOT_TOKEN
TOKEN = os.getenv("BOT_TOKEN")

# Створюємо об'єкт бота, передаючи йому зчитаний токен
bot = telebot.TeleBot(TOKEN)


# Декоратор: вказує, що функція start спрацьовує на команду /start
@bot.message_handler(commands=["start"])
def start(message):
    # Відправляємо вітання у чат користувача за його ID (message.chat.id)
    bot.send_message(
        message.chat.id,
        "Привіт! Напиши мені повідомлення, а я його продублюю.",
    )


# Декоратор: перехоплює будь-які звичайні текстові повідомлення від користувача
@bot.message_handler(content_types=["text"])
def echo(message):
    # Повертаємо отриманий текст (message.text) назад у той самий чат
    bot.send_message(message.chat.id, message.text)


# Головна функція, яка відповідає за запуск бота
def main():
    # Виводимо повідомлення в консоль PyCharm для перевірки роботи
    print("Бот запущений...")
    # Запускаємо нескінченне опитування серверів Telegram на нові повідомлення
    bot.infinity_polling()


# Точка входу: код виконається лише при прямому запуску файлу main.py
if name == "main":
    main()
    
