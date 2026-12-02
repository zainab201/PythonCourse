import sqlite3
import os
fin_data = sqlite3.connect("finance.db", check_same_thread=False)
cursor = fin_data.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS Users(
            tg_id INTEGER PRIMARY KEY,
             currency TEXT)''')
fin_data.commit()
cursor.execute('''CREATE TABLE IF NOT EXISTS Finances(
               tg_id INTEGER,
               currency TEXT,
               sum_bal REAL,
               category TEXT,
               date TEXT,
               operation_type TEXT)''')
fin_data.commit()
def find_user(tg_id):
   cursor.execute('SELECT * FROM Users WHERE tg_id = ?',  (tg_id,))
   return cursor.fetchone()
def add_user(tg_id, currency):
    if find_user(tg_id) is None:
     cursor.execute('INSERT INTO Users(tg_id, currency) VALUES (?, ?)', (tg_id, currency))
    fin_data.commit()
def add_fin(tg_id, currency, sum_bal, category, date, operation_type):
   cursor.execute('INSERT INTO Finances(tg_id, currency, sum_bal, category, date, operation_type) VALUES (?, ?, ?, ?, ?, ?)', 
         (tg_id, currency, sum_bal,category, date, operation_type))
   fin_data.commit()
def get_user_fin(tg_id):
   cursor.execute('SELECT * FROM Finances WHERE tg_id = ?', (tg_id, ))
   return cursor.fetchall()
def analytics(tg_id):
   transact = get_user_fin(tg_id)
   income = 0
   expense = 0
   for i in range(len(transact)):
      if transact[i][5] == "доход":
         income += int(transact[i][2])
      elif transact[i][5] == "расход":
         expense += int(transact[i][2])
   return income, expense
def count_balance(tg_id):
   income, expense = analytics(tg_id)
   total = income - expense
   return total
def analytics_category(tg_id):
   transact = get_user_fin(tg_id)
   incomes = {}
   expenses = {}
   for i in range(len(transact)):
      ctg = transact[i][3]
      total_sum = transact[i][2]
      if transact[i][5] == "доход":
         if ctg not in incomes:
            incomes[ctg] = 0
         incomes[ctg] += total_sum
      elif transact[i][5] == "расход":
         if ctg not in expenses:
            expenses[ctg] = 0
         expenses[ctg] += total_sum
   return incomes, expenses

def delete_acc_user(tg_id):
   cursor.execute(
      'DELETE FROM Finances WHERE tg_id = ?', (tg_id,)
   )
   cursor.execute(
      'DELETE FROM Users WHERE tg_id = ?', (tg_id,)
   )
   fin_data.commit()
   files = [f"linegraph_{tg_id}.png", f"incomes_{tg_id}.png", f"expenses_{tg_id}.png"]
   for i in files:
      if os.path.exists(i):
         os.remove(i)

def print_users():
   cursor.execute('SELECT * FROM Users')
   users = cursor.fetchall()
   for user in users:
       print(user)
print_users()