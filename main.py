import os
import telebot
from flights import flight_search_links

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "¡Hola! Soy Jarvis. 🚀")

@bot.message_handler(commands=["vuelos"])
def vuelos(message):
    bot.reply_to(message, "✈️ Preparando tus búsquedas de vuelos...")

    for destination, url in flight_search_links():
        bot.send_message(
            message.chat.id,
            f"🌎 {destination}\n{url}"
        )

@bot.message_handler(func=lambda message: True)
def respond(message):
    bot.reply_to(message, f"Recibí tu mensaje: {message.text}")

print("Jarvis está funcionando...")
bot.infinity_polling()
