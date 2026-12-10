n = int(input("Введите n: "))

grid = [[0] * n for _ in range(n)]
x, y = n // 2, n // 2   # центр
grid[y][x] = 1
num = 2
total = n * n

# направления: вправо, вниз, влево, вверх
directions = ((1, 0), (0, 1), (-1, 0), (0, -1))

for seg_num in range(2 * n):
    if num > total:
        break
    length = seg_num // 2 + 1   # длины сегментов: 1,1,2,2,3,3...
    dx, dy = directions[seg_num % 4]
    for _ in range(length):
        if num > total:
            break
        x += dx
        y += dy
        grid[y][x] = num
        num += 1

width = len(str(n * n))
for row in grid:
    print(" ".join(f"{v:{width}d}" for v in row))
