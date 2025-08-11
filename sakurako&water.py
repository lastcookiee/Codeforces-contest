def minimal_disturbance(t, test_cases):
    results = []
    
    for n, a in test_cases:
        disturbance = 0
        
        for i in range(n - 1):
            if a[i] == a[i + 1]:
                disturbance += 1
        
        if disturbance == 0:
            results.append(0)
            continue
        
        minimal_disturbance = disturbance
        
        for i in range(1, n - 1):
            if a[i] == a[i - 1] or a[i] == a[i + 1]:
                new_disturbance = disturbance
                
                if a[i] == a[i - 1] and (i - 1 != n - i - 1):
                    new_disturbance -= 1
                
                if a[i] == a[i + 1] and (i + 1 != n - i - 1):
                    new_disturbance -= 1
                
                minimal_disturbance = min(minimal_disturbance, new_disturbance)
        
        results.append(minimal_disturbance)
    
    return results


t = int(input())
test_cases = []

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    test_cases.append((n, a))

results = minimal_disturbance(t, test_cases)

for result in results:
    print(result)
