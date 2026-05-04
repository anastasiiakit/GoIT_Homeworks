# Перше завдання
from datetime import datetime

def get_days_from_today(date):
        input_date = datetime.strptime(date, "%Y-%m-%d")
        today = datetime.today()
        diff = today - input_date
        return diff.days

while True:
    user_date = input("Введіть дату у форматі РРРР-ММ-ДД:\n")
    try:
        result = get_days_from_today(user_date)
        print(result)
        break
    except ValueError:
        print("Неправильний формат дати. Спробуйте ще раз.")

#print(get_days_from_today(user_date))

# Друге завдання
import random

def get_numbers_ticket(min, max, quantity):
    if min < 1 or max > 1000 or min > max or quantity < 1 or quantity > (max - min + 1):
        return []
    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)