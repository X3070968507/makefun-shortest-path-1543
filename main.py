import os
import sys
from heapq import heappop, heappush

# Group queries by source and run one Dijkstra per distinct source,
# stopping early once every target asked from that source is settled.
# Zero-weight edges are fine for Dijkstra, and exact Python ints
# keep path totals past 2**53 precise.


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v, w))
    answers = ["-1"] * q
    by_source = {}
    for qi in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        if s == t:
            answers[qi] = "0"
        elif 0 <= s < n and 0 <= t < n:
            by_source.setdefault(s, []).append((t, qi))
    inf = float("inf")
    for s, targets in by_source.items():
        want = {}
        for t, qi in targets:
            want.setdefault(t, []).append(qi)
        remaining = len(want)
        dist = [inf] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            hit = want.pop(u, None)
            if hit is not None:
                text = str(d)
                for qi in hit:
                    answers[qi] = text
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
    return "\n".join(answers) + ("\n" if q else "")


def main():
    names = []
    if os.path.isdir("/input"):
        names = sorted(os.listdir("/input"))
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        os.makedirs("/output", exist_ok=True)
        stem = name[:-3] if name.endswith(".in") else name
        with open(os.path.join("/output", stem + ".out"), "w") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
