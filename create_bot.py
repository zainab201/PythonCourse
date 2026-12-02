import telebot
from dotenv import load_dotenv
import os
load_dotenv("token.env")
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)