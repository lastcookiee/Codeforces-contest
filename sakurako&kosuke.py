def winner(n):
    position = 0
    i = 1
    while True:
        position -= (2 * i - 1)
        if abs(position) > n:
            return "Sakurako"
        i += 1
        position += (2 * i - 1)
        if abs(position) > n:
            return "Kosuke"
        i += 1

t = int(input())
for _ in range(t):
    n = int(input())
    print(winner(n))
