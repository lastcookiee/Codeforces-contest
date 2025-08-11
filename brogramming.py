t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    if '1' not in s:
        print(0)
        continue
    if '0' not in s:
        print(1)
        continue
    transitions = 0
    for i in range(1, n):
        if s[i] != s[i-1]:
            transitions += 1
    if s[0] == '1':
        if s[-1] == '1':
            transitions += 1
        else:
            transitions += 2
    print(transitions)