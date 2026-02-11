R = int(input())
G = int(input())
B = int(input())

S = R + G + B
M = max(R, G, B)

print(min(S, 2 * (S - M) + 1))









V = int(input())
S = input().strip()

# степени для десятичных приставок
powers = {
    "KB": 3,
    "MB": 6,
    "GB": 9,
    "TB": 12,
    "PB": 15
}

# переводим в байты
total_bytes = V * (10 ** powers[S])

# бинарные степени
units = [50, 40, 30, 20, 10, 0]

for p in units:
    value = total_bytes // (2 ** p)
    print(value)
    total_bytes %= (2 ** p)
