# films = ("Интерстеллар", "Начало", "Матрица", "Зелёная миля", "Форрест Гамп")
#
# print("Первый фильм:", films[0])
# print("Последний фильм:", films[-1])
#
# print("Всего фильмов:", len(films))
#
# try:
#     films[0] = "Аватар"
# except TypeError as e:
#     print("Ошибка:", e)



# menu = {
#     "Пицца": 350,
#     "Бургер": 250,
#     "Суп": 150
# }
#
# menu["Салат"] = 200
#
# menu["Пицца"] = 400
#
# del menu["Суп"]
#
# for dish, price in menu.items():
#     print(f"{dish}: {price} сом")


# student = {
#     "name": "Иса",
#     "age": 16,
#     "city": "Ош",
#     "university": "IT"
# }
#
# student["hobby"] = "программирование"
#
# student["age"] += 1
#
#
# print(student)


# try:
#     a = int(input("Введите первое число: "))
#     b = int(input("Введите второе число: "))
#     result = a / b
#     print("Результат:", result)
# except ZeroDivisionError:
#     print("Ошибка: на ноль делить нельзя!")



# try:
#     x = float(input("Введите первое число: "))
#     y = float(input("Введите второе число: "))
#     op = input("Введите операцию (+, -, *, /): ")
#
#     if op == "+":
#         print("Результат:", x + y)
#     elif op == "-":
#         print("Результат:", x - y)
#     elif op == "*":
#         print("Результат:", x * y)
#     elif op == "/":
#         print("Результат:", x / y)
#     else:
#         print("Неизвестная операция!")
# except ValueError:
#     print("Ошибка: введите числа, а не буквы!")
# except ZeroDivisionError:
#     print("Ошибка: деление на ноль!")



# try:
#     age = int(input("Введите ваш возраст: "))
#     print(f"Тебе {age} лет")
# except ValueError:
#     print("Введите число, а не текст!")
