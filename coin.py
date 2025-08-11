import heapq

def max_coins(test_cases):
    results = []
    for case in test_cases:
        n, a = case
        heap = []
        for num in a:
            heapq.heappush(heap, -abs(num))
        coins = 0
        while heap:
            max_abs = -heapq.heappop(heap)
            coins += max_abs
        results.append(coins)
    return results

t = int(input())
test_cases = []
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    test_cases.append((n, a))

results = max_coins(test_cases)
for res in results:
    print(res)