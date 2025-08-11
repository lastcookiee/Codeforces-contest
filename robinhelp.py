def robin_hood(n, k, gold_list):
    robin_gold = 0
    people_given_gold = 0

    for gold in gold_list:
        if gold >= k:
            robin_gold += gold
        elif gold == 0:
            if robin_gold > 0:
                robin_gold -= 1
                people_given_gold += 1
    
    return people_given_gold

t = int(input("Enter the number of test cases: "))
results = []

for _ in range(t):
    n = int(input("Enter the number of people: "))
    k = int(input("Enter the threshold (k): "))
    gold_list = list(map(int, input(f"Enter the gold amounts for {n} people (space-separated): ").split()))
    result = robin_hood(n, k, gold_list)
    results.append(result)

print("\nNumber of people who received gold:")
for res in results:
    print(res)
