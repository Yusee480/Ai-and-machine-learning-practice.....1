count = 0
for i in range(1, 5):
    for j in range(1, 5):
        if j == i:
            break
        count = count + i * j
print(i, count)