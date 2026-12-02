import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from database import get_user_fin,  analytics_category

def linegraph(tg_id):
 operations = get_user_fin(tg_id)
 dates = []
 incomes = []
 expenses = []
 for i in range(len(operations)):
  if operations[i][4] not in dates:
   dates.append(operations[i][4])
 dates.sort()
 for j in range(len(dates)):
  sum_inc = 0
  sum_out = 0
  for i in range(len(operations)):
   if operations[i][4] == dates[j]:
    if operations[i][5] == "доход":
     sum_inc += operations[i][2]
    else:
     sum_out += operations[i][2]
  incomes.append(sum_inc)
  expenses.append(sum_out)
 plt.title("Аналитика расходов и доходов")
 plt.xlabel("Дата")
 plt.ylabel("Сумма")
 plt.plot(dates, incomes, marker="o", label="доходы")
 plt.plot(dates, expenses, marker="o", label="расходы")
 plt.legend()
 plt.savefig(f"linegraph_{tg_id}.png")
 plt.close()

def piechart(tg_id):
 incomes, expenses = analytics_category(tg_id)
 if incomes:
  plt.figure()
  plt.pie(incomes.values(), labels=incomes.keys(), autopct='%1.1f%%')
  plt.title("Доходы по категориям")
  plt.savefig(f"incomes_{tg_id}.png")
  plt.close()
 if expenses:
  plt.figure()
  plt.pie(expenses.values(), labels=expenses.keys(), autopct='%1.1f%%')
  plt.title("Расходы по категориям")
  plt.savefig(f"expenses_{tg_id}.png")
  plt.close()

  