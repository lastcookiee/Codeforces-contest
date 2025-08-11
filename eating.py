import sys
data = sys.stdin.buffer.read().split()
if not data:
    sys.exit(0)
it = iter(data)
t = int(next(it))
res = []
for _ in range(t):
    n = int(next(it))
    q = int(next(it))
    w = [int(next(it)) for _ in range(n)]
    b = w[::-1]
    for _ in range(q):
        x = int(next(it))
        cur = x
        cnt = 0
        for v in b:
            if cur >= v:
                cur ^= v
                cnt += 1
            else:
                break
        res.append(str(cnt))
sys.stdout.write("\n".join(res))
