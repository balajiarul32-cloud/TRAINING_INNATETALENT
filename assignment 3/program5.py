n = int(input())

digits = sorted(set(str(abs(n))), reverse=True)

if len(digits) < 2:
    print(-1)
else:
    print(digits[1])