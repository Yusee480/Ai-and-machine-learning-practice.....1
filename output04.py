p = 5
q = 2
r = 7
v = -q ** 2 + p * r // q - r % p ** 2
w = p - q * r % 4 + -p // q
print(v, w)
if not v > w and p < r or q > p and r > q:
    print("one", v + w * q)
elif v == p * q + q or w < 0:
    print("two", -w ** 2)
else:
    print("three")
if p < r < q * 4 > r > v - 20 == -8:
    print("four")
if not p % q == r % q and q ** 3 > r or w == 0:
    print("five", p ** q // r % q)