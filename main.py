def print_QA(name):
   print(f'Hi, {name}')
   print(f'Friday')
print_QA
age = 65
if age < 18:
    print("Несовершеннолетний")
    print("Доступ ограничен")
elif age >= 18 and age < 65:
    print("Взрослый")
    print("Доступ разрешен")
else:
    print("Пенсионер")
    print("Специальный доступ")
    # Результат: "Взрослый" и "Доступ разрешен"

if __name__ == '__main__':
   print(f'hello')
   print_QA('PyCharm')

for i in range(5):
    print(i) # Выведет числа от 0 до 4

fruits = ['Яблоко', 'Банан', 'Апельсин']
for i in fruits:
    print(i)

# Пример цикла While
count = 0
while count < 10:
    print(count)
    count += 2 # Важно: не забывайте обновлять условие!



