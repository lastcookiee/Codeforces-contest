import sys,sys
import sys,sys
input_data = sys.stdin.read().strip().split()
if not input_data: 
    exit(0)
it = iter(input_data)
t = int(next(it))
out_lines = []
for _ in range(t):
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    first = {}
    last = {}
    for i, x in enumerate(a, start=1):
        if x not in first:
            first[x] = i
        last[x] = i
    groups = [[] for _ in range(n+1)]
    for x in first:
        groups[last[x]].append(first[x])
    size = n

    size_tree = 1
    while size_tree < size:
        size_tree *= 2
    seg = [0]*(2*size_tree)
    idx = [0]*(2*size_tree)
    lazy = [0]*(2*size_tree)
    for i in range(size):
        seg[size_tree+i] = i+1
        idx[size_tree+i] = i+1
    for i in range(size, size_tree):
        seg[size_tree+i] = -10**9
        idx[size_tree+i] = 10**9
    for i in range(size_tree-1,0,-1):
        if seg[2*i] > seg[2*i+1]:
            seg[i] = seg[2*i]
            idx[i] = idx[2*i]
        elif seg[2*i] < seg[2*i+1]:
            seg[i] = seg[2*i+1]
            idx[i] = idx[2*i+1]
        else:
            seg[i] = seg[2*i]
            idx[i] = min(idx[2*i], idx[2*i+1])
    def apply(node, val, length):
        seg[node] += val
        lazy[node] += val
    def push(node):
        if lazy[node]:
            apply(2*node, lazy[node], 0)
            apply(2*node+1, lazy[node], 0)
            lazy[node] = 0
    def update_range(l, r, val, node, nl, nr):
        if r < nl or nr < l:
            return
        if l <= nl and nr <= r:
            apply(node, val, nr-nl+1)
            return
        mid = (nl+nr)//2
        push(node)
        update_range(l, r, val, 2*node, nl, mid)
        update_range(l, r, val, 2*node+1, mid+1, nr)
        if seg[2*node] > seg[2*node+1]:
            seg[node] = seg[2*node]
            idx[node] = idx[2*node]
        elif seg[2*node] < seg[2*node+1]:
            seg[node] = seg[2*node+1]
            idx[node] = idx[2*node+1]
        else:
            seg[node] = seg[2*node]
            idx[node] = min(idx[2*node], idx[2*node+1])
    def query_range(l, r, node, nl, nr):
        if r < nl or nr < l:
            return (-10**9, 10**9)
        if l <= nl and nr <= r:
            return (seg[node], idx[node])
        mid = (nl+nr)//2
        push(node)
        left = query_range(l, r, 2*node, nl, mid)
        right = query_range(l, r, 2*node+1, mid+1, nr)
        if left[0] > right[0]:
            return left
        elif left[0] < right[0]:
            return right
        else:
            return (left[0], min(left[1], right[1]))
    best_val = -10**9
    best_len = 0
    best_l = 0
    best_r = 0
    for r in range(1, n+1):
        for f_val in groups[r]:
            update_range(1, f_val, 1, 1, 1, size_tree)
        qval, qidx = query_range(1, r, 1, 1, size_tree)
        cand = qval - (r + 1)
        rem_len = r - qidx + 1
        if cand > best_val or (cand == best_val and rem_len > best_len):
            best_val = cand
            best_len = rem_len
            best_l = qidx
            best_r = r
    if best_val < 0:
        out_lines.append("0")
    else:
        out_lines.append(f"{best_l} {best_r}")
sys.stdout.write("\n".join(out_lines))
