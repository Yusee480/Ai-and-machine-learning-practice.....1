s = "Structured Programming"
a = s[3:9]
b = s[-4:]
c = s[::5]
print(a, b, c)
if a.find("t") > 1 and len(b) == 4 or c == "":
    print("first", s.find("r"))
    if s[11:14].upper() == "PRO":
     print("second", s[11:14].lower())
    elif len(s) % 2 == 0:
       print("third")
else:
    print("fourth")
print(s.replace("r", "R", 1)[:6])
print(a)
print(b)