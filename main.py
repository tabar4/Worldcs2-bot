import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@cs2worldhub"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "🔥 WorldCs2 Bot ажиллаж байна!")

print("WorldCs2 Bot started!")
bot.infinity_polling()
