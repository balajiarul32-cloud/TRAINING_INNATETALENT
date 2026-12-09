L, R = map(int, input().split())

perfect = []

for num in range(L, R + 1):
    if num == 1:
        continue

    s = 1  # 1 is a proper divisor of every number > 1

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            s += i
            if i != num // i:
                s += num // i

    if s == num:
        perfect.append(str(num))

if perfect:
    print(" ".join(perfect))
else:
    print("No perfect numbers")