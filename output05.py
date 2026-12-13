m = 9
n = 4
k = 2
result = m - n * k ** 2 // 3 + m % n * k
flag = result > n * k or m // n ** k == 0 and not m < n
print(result, flag)
if flag and result % k == 1 or m * k > 20 and n * k < m:
    total = m // k + n % k * 10 - result
    print("X", total)
    if total < 0 or total > m and not total == 0:
        print("Y", total * -1 + k ** k)
    elif total == 0:
        print("Z")
if result != m - n and k ** n // n + m % k * 3 == 7 or m < n:
    print("W", k ** n // n + m % k * 3)
else:
    print("V", k ** n // n + m % k * 3)