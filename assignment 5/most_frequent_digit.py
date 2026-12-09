n = input().strip()

freq = [0] * 10

for digit in n:
    freq[int(digit)] += 1

max_freq = max(freq)

for i in range(10):
    if freq[i] == max_freq:
        print(i)
        break