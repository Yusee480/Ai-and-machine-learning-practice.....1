word = "Bangladesh"
result = ""
for ch in word:
    if ch in "aeiou":
        continue
    if ch == "d":
     break
result = result + ch.upper()
print(result, len(result))