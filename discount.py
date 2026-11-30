import sys

price = input("Введите цену: ")
count = input("Введите количество: ")

if price >= 1000:
    disc = 15

if price >= 500 and price < 1000:
    disc = 10

if price >= 100 and price < 500:
    disc = 5

if price < 100:
    disc = 0

total = int(price) * int(count)
total2 = total - total * disc / 100

print("Сумма со скидкой:", total2)
