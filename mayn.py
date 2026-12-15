
import os
import telebot

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "¡Hola! Soy Jarvis, tu asistente personal. Ya estoy conectado. 🚀"
    )

@bot.message_handler(func=lambda message: True)
def respond(message):
    bot.reply_to(
        message,
        f"Recibí tu mensaje: {message.text}"
    )

print("Jarvis está funcionando...")
bot.infinity_polling()
