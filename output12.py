for i in range(5, 0, -1):
    if i == 3:
        print("skip")
        continue
    line = ""
    for j in range(1, 6):
        if j > i:
            break
        if (i + j) % 2 == 1:
            line = line + "#"
        else:
             line = line + str(j)
        print(line)
print("done")