# Precompute factorials of digits 0-9
fact = [1] * 10
for i in range(1, 10):
    fact[i] = fact[i - 1] * i

L, R = map(int, input().split())

result = []

for num in range(L, R + 1):
    temp = num
    s = 0

    if num == 0:
        s = fact[0]
    else:
        while temp > 0:
            digit = temp % 10
            s += fact[digit]
            temp //= 10

    if s == num:
        result.append(str(num))

if result:
    print(" ".join(result))
else:
    print(-1)