n = int(input())

temp = abs(n)
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp = temp // 10

if n < 0:
    rev = -rev

print(rev)