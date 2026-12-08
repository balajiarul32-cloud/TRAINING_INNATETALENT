n = int(input())

if n < 0:
    print("NO")
elif str(n) == str(n)[::-1]:
    print("YES")
else:
    print("NO")