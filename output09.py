x = 1
total = 0
while True:
    x = x * 2
    if x % 3 == 1:
        total = total + x
    if x > 40:
        break
    print(x, total)
print("Stop at", x, "with", total)