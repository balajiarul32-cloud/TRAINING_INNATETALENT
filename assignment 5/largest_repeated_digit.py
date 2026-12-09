n = input().strip()

freq = [0] * 10

for digit in n:
    freq[int(digit)] += 1

ans = -1

for i in range(9, -1, -1):
    if freq[i] >= 2:
        ans = i
        break

print(ans)