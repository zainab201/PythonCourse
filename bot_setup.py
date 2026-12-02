import telebot
from create_bot import bot
from database import *
from datetime import date
from graphs import linegraph, piechart
@bot.message_handler(commands=['start'])
def start(message):
    tg_id = message.from_user.id
    if find_user(tg_id) is None:
     keyboard = telebot.types.ReplyKeyboardMarkup(
     resize_keyboard=True
    )
     keyboard.add(
        "UZS", "USD", "RUB"
    )
     msg = bot.send_message(
        message.chat.id,
        "Выберите валюту",
        reply_markup=keyboard
    )
     bot.register_next_step_handler(msg, choose_cur)
    else: 
      menu(message)
def menu(message):
   keyboard = telebot.types.ReplyKeyboardMarkup(
     resize_keyboard = True
  )
   keyboard.add(
      "Внести доход", "Внести расход", "Аналитика", "Баланс", "Удалить аккаунт"
   )
   bot.send_message(
      message.chat.id,
      "Выберите опцию:",
      reply_markup=keyboard
   )
@bot.message_handler(func=lambda message: message.text in ["UZS", "USD", "RUB"])
def choose_cur(message):
   tg_id = message.from_user.id
   currency = message.text
   if currency not in ["UZS", "USD", "RUB"]:
      msg = bot.send_message(message.chat.id, "Выберите предложенную валюту")
      bot.register_next_step_handler(msg, choose_cur)
      return
   add_user(tg_id, currency)
   menu(message)
   
@bot.message_handler(func=lambda message: message.text == "Внести доход")
def msg_income(message):
   msg = bot.send_message(message.chat.id, "Введите сумму")
   bot.register_next_step_handler(msg, get_income)

def get_income(message): 
   if message.content_type != "text":
      msg1 = bot.send_message(message.chat.id, "Неверный формат! Попробуйте еще раз")
      bot.register_next_step_handler(msg1, get_income)
      return
   try:
    sum_income = float(message.text)
    msg_next = bot.send_message(message.chat.id, "Категория дохода")
    bot.register_next_step_handler(msg_next, sort_category, sum_income)
   except ValueError:
      msg = bot.send_message(message.chat.id, "Неверный формат. Попробуйте еще раз")
      bot.register_next_step_handler(msg, get_income)
def sort_category(message, sum_income):
   if message.content_type != "text":
      msg = bot.send_message(
         message.chat.id,
         "Неверный формат. Попробуйте еще раз"
      )
      bot.register_next_step_handler(msg, sort_category, sum_income)
      return
   tg_id = message.from_user.id
   cur_user = find_user(tg_id)
   currency = cur_user[1]
   category = message.text
   bot.send_message(message.chat.id, f"Категория: {category}")
   today = str(date.today())
   add_fin(tg_id, currency, sum_income, category, today, "доход")
   menu(message)

@bot.message_handler(func=lambda message: message.text == "Внести расход")
def msg_expense(message):
   msg = bot.send_message(message.chat.id, "Введите сумму")
   bot.register_next_step_handler(msg, get_expense)

def get_expense(message):
   if message.content_type != "text":
      msg1 = bot.send_message(message.chat.id, "Неверный формат! Попробуйте еще раз")
      bot.register_next_step_handler(msg1, get_income)
      return
   try:
    sum_expense = float(message.text)
    msg_next = bot.send_message(message.chat.id, "Категория расхода")
    bot.register_next_step_handler(msg_next, sort_category_ex, sum_expense)
   except ValueError:
      msg = bot.send_message(message.chat.id, "Неверный формат. Попробуйте еще раз")
      bot.register_next_step_handler(msg, get_expense)

def sort_category_ex(message, sum_ex):
   if message.content_type != "text":
      msg = bot.send_message(
         message.chat.id,
         "Неверный формат. Попробуйте еще раз"
      )
      bot.register_next_step_handler(msg, sort_category_ex, sum_ex)
      return
   tg_id = message.from_user.id
   cur_user = find_user(tg_id)
   currency = cur_user[1]
   category = message.text
   bot.send_message(message.chat.id, f"Категория: {category}")
   today = str(date.today())
   add_fin(tg_id, currency, sum_ex, category, today, "расход")
   menu(message)

@bot.message_handler(func=lambda message: message.text == "Баланс")
def show_balance(message):
   tg_id = message.from_user.id
   cur_bal = count_balance(tg_id)
   bot.send_message(
      message.chat.id,
      f"Ваш текущий баланс: {cur_bal}"
   )
   menu(message)

@bot.message_handler(func=lambda message: message.text == "Аналитика")
def statist(message):
   tg_id = message.from_user.id
   income, expense = analytics(tg_id)
   if income == 0 and expense == 0:
      bot.send_message(
         message.chat.id,
         "У вас пока нет транзакций"
      )
      menu(message)
      return
   bot.send_message(
      message.chat.id,
      f"Аналитика доходов: {income}\n и расходов: {expense}"
   )
   linegraph(tg_id)
   with open(f"linegraph_{tg_id}.png", "rb") as photo:
      bot.send_photo(message.chat.id, photo)
   piechart(tg_id)
   with open(f"incomes_{tg_id}.png", "rb") as photo:
      bot.send_photo(message.chat.id, photo)
   with open(f"expenses_{tg_id}.png", "rb") as photo:
      bot.send_photo(message.chat.id, photo)
   menu(message)
@bot.message_handler(func=lambda message: message.text == "Удалить аккаунт")
def delete_account(message):
   tg_id = message.from_user.id
   delete_acc_user(tg_id)
   bot.send_message(
        message.chat.id,
        "Все данные удалены."
    )
   start(message)

@bot.message_handler(content_types=['photo', 'sticker', 'voice', 'video', 'document', 'text'])
def wrong_format(message):
    bot.send_message(
        message.chat.id,
        "Неверный формат, выберите одну из опций"
    )

