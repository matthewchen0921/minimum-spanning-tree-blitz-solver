"""Exact minimum spanning tree weight, or -1 when disconnected.

Reads the single /input/<id>.in graph (n m, then m lines u v w with
0 <= w < 2**62) and writes the answer to /output/<id>.out. Sparse
graphs use Kruskal over edges packed into single ints; dense small
graphs use Prim over a min-edge matrix. All arithmetic is exact
integer arithmetic, so totals past 2**63 print in full.
"""

import os


def solve(data):
    head, _, _ = data.partition(b"\n")
    n_b, m_b = head.split()
    n = int(n_b)
    m = int(m_b)
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    a = list(map(int, data.split()))
    if n <= 1200 and m > n * n // 8:
        return prim_dense(n, a)
    return kruskal(n, a)


def kruskal(n, a):
    # Pack each edge into one int: weight in the high bits, then the two
    # endpoints (each below 65536 since n <= 50000). Sorting plain ints
    # beats sorting tuples, and loops are dropped before the sort.
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(a[2::3], a[3::3], a[4::3]) if u != v]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def prim_dense(n, a):
    # Dense small graphs: Prim over a min-edge matrix. Extraction is a
    # C-level min/index scan and relaxation a single list comprehension,
    # which beats sorting and scanning tens of thousands of edges when
    # almost every pair of vertices is joined.
    inf = 1 << 62
    mat = [[inf] * n for _ in range(n)]
    for u, v, w in zip(a[2::3], a[3::3], a[4::3]):
        if w < mat[u][v]:
            mat[u][v] = w
            mat[v][u] = w
    dist = mat[0][:]
    used = bytearray(n)
    used[0] = 1
    dist[0] = inf
    total = 0
    for _ in range(n - 1):
        d = min(dist)
        if d >= inf:
            return -1
        u = dist.index(d)
        total += d
        used[u] = 1
        row = mat[u]
        dist = [inf if s else (x if x < y else y)
                for x, y, s in zip(dist, row, used)]
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
