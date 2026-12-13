a = 6
b = 4
c = 3
x = a + b * c ** 2 // a - c % b * 2
y = a * b // c ** 2 + a % c - b ** 2 // c * 2
print(x, y)
if x > a * b or y < 0 and not a > b or c == b - 1:
    print("A", x - y * c)
if x % b == 1 and y + c > 0 or a // c ** 2 == 0 and not x < y:
    print("B", a ** 2 % b + c * 2 - x // c)
else:
    print("C")