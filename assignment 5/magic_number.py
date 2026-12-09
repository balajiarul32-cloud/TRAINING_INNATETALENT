n = int(input())

while n >= 10:
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    n = s

if n == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")