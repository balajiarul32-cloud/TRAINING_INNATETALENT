def count_divisors(n):
    count = 0
    i = 1

    while i * i <= n:
        if n % i == 0:
            if i == n // i:
                count += 1
            else:
                count += 2
        i += 1

    return count

N, K = map(int, input().split())

num = N + 1

while True:
    if count_divisors(num) == K:
        print(num)
        break
    num += 1