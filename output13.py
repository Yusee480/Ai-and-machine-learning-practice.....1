total = 0
row = 1
while row <= 4:
    col = row
    while col <= 4:
            if (row + col) % 3 == 0:
                col = col + 1
                continue
    total = total + col
    col = col + 1
    print("row", row, "total", total)
    row = row + 1