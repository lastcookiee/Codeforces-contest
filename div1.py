import sys

def solve():
    input = sys.stdin.read().split()
    ptr = 0
    t = int(input[ptr])
    ptr += 1
    for _ in range(t):
        n = int(input[ptr])
        ptr += 1
        x = list(map(int, input[ptr:ptr + n]))
        ptr += n
        present = [False] * (n + 2)
        for num in x:
            present[num] = True
        missing = -1
        for i in range(1, n + 1):
            if not present[i]:
                missing = i
                break
        if missing != -1:
            j = x[0]
            if j == missing:
                j = x[1] if n >= 2 else 1
            print(f"? {missing} {j}")
            sys.stdout.flush()
            res = int(input[ptr])
            ptr += 1
            if res == 0:
                print("! A")
            else:
                print("! B")
            sys.stdout.flush()
        else:
            i1, j1 = 1, 2
            print(f"? {i1} {j1}")
            sys.stdout.flush()
            d1 = int(input[ptr])
            ptr += 1
            print(f"? {j1} {i1}")
            sys.stdout.flush()
            d2 = int(input[ptr])
            ptr += 1
            if d1 != d2:
                print("! A")
            else:
                print("! B")
            sys.stdout.flush()

if __name__ == "__main__":
    solve()