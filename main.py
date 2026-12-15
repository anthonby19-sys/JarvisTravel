
import os
import telebot
from flights import flight_search_links, buscar_vuelo_prueba

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "¡Hola! Soy Jarvis, tu asistente personal. 🚀"
    )


@bot.message_handler(commands=["vuelos"])
def vuelos(message):
    bot.reply_to(
        message,
        "✈️ Preparando tus búsquedas de vuelos..."
    )

    for destination, url in flight_search_links():
        bot.send_message(
            message.chat.id,
            f"🌎 {destination}\n{url}"
        )


@bot.message_handler(commands=["prueba"])
def prueba(message):
    bot.reply_to(
        message,
        "✈️ Consultando precios de vuelos..."
    )

    try:
        resultado = buscar_vuelo_prueba()

        for i in range(0, len(resultado), 3500):
            bot.send_message(
                message.chat.id,
                resultado[i:i + 3500]
            )

    except Exception as e:
        bot.send_message(
            message.chat.id,
            f"Error al consultar vuelos: {e}"
        )


@bot.message_handler(func=lambda message: True)
def respond(message):
    bot.reply_to(
        message,
        f"Recibí tu mensaje: {message.text}"
    )


print("Jarvis está funcionando...")

bot.infinity_polling()
