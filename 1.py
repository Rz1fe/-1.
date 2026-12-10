num = int(input("Введите число: "))
n = abs(num)          
total = 0
while n > 0:
    total += n % 10   
    n //= 10          
print(total)
