for n in range(10, 22, 3):
    if n % 2 == 0:
        if n % 4 == 0:
            print(n, "A")
        else:
            print(n, "B")
    elif n % 5 == 0 or n > 18:
        print(n, "C")
    else:
        print(n, "D")