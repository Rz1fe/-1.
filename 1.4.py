n = int(input("Введите высоту пирамиды: "))

for row in range(1, n + 1):
    line = ""
    # возрастающая часть: 1..row
    for i in range(1, row + 1):
        line += str(i)
    # убывающая часть: row-1..1
    for i in range(row - 1, 0, -1):
        line += str(i)
    print(" " * (n - row) + line)
