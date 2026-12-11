import os
import sys


def solve(data):
    # Cheap exits from the header alone: one vertex is connected with
    # weight 0, and fewer than n-1 edges can never connect the graph.
    head = data.split(b"\n", 1)[0].split()
    n = int(head[0])
    if n == 1:
        return 0
    if int(head[1]) < n - 1:
        return -1
    nums = list(map(int, data.split()))
    # Pack each edge into one int: weight in the high bits, then the two
    # endpoints (each < 50000 < 2**16). Sorting packed ints orders by
    # weight with a single C-level comparison per pair, no tuple churn.
    edges = [(w << 32) | (u << 16) | v
             for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        if u == v:
            continue  # a loop never joins two components
        ru = parent[u]
        if ru != u:
            while parent[ru] != ru:
                ru = parent[ru]
            parent[u] = ru
        rv = parent[v]
        if rv != v:
            while parent[rv] != rv:
                rv = parent[rv]
            parent[v] = rv
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return total if taken == need else -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        answer = solve(data)
        out = "/output/" + (name[:-3] + ".out" if name.endswith(".in")
                            else name + ".out")
        with open(out, "w") as f:
            f.write(str(answer) + "\n")
    else:
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")


if __name__ == "__main__":
    main()
