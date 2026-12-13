a = 17
b = 4
c = a % b * 3 + a // b
if c >= a or not b > 3:
    print("one")
if c % 2 == 1 and a > b * 4:
    print("two", c)
elif c > 5:
    print("three")
else:
    print("four")
if a - b * 4 == 1 or c < 0 and a < 0:
    print("five", a - b * 4)