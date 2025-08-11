def is_even_leaves(n, k):
    total_leaves = 0
    for year in range(max(1, n - k + 1), n + 1):
        total_leaves += year
    return "YES" if total_leaves % 2 == 0 else "NO"

t = int(input())
results = []

for _ in range(t):
    n, k = map(int, input().split())
    result = is_even_leaves(n, k)
    results.append(result)

for res in results:
    print(res)
