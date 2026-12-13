n = 47
steps = 0
total = 0
while n > 1:
    steps = steps + 1
    if n % 3 == 0:
        n = n // 3
        continue
    if steps > 6:
        break
    total = total + n % 10
    n = n - 4
    print(steps, n, total)
print("End:", steps, n, total)