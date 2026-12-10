count = int(input("Сколько чисел вы хотите ввести? "))

numbers = []
for i in range(1, count + 1):
    num = int(input(f"Введите число {i}: "))
    numbers.append(num)

maximum = numbers[0]
minimum = numbers[0]
total = 0
for num in numbers:
    if num > maximum:
        maximum = num
    if num < minimum:
        minimum = num
    total += num

average = total / count

above = 0
for num in numbers:
    if num > average:
        above += 1

print("Результаты:")
print(f"Максимальное: {maximum}")
print(f"Минимальное: {minimum}")
print(f"Среднее: {average}")
print(f"Чисел больше среднего: {above}")
