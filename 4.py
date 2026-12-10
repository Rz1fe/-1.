from random import randint

random_num = randint(1, 100)
print("Я загадал число от 1 до 100. Угадайте!")

num = int(input("Ваш вариант: "))
while num != random_num:
    if num > random_num:
        print("Меньше")
    else:
        print("Больше")
    num = int(input("Ваш вариант: "))

print("Угадал!")
