s = " Python is fun "
t = s.strip()
u = t.upper().replace("IS", "WAS")
print(len(s), len(t), len(u))
print(u.find("WAS"), u.find("is"), t.find("n"))
print(u[-3:] + t[:2].lower() + "!")