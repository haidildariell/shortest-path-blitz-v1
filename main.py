import os
import sys
from heapq import heappop, heappush


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_name = names[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Packed CSR adjacency: offsets / targets / weights.
    out_deg = [0] * n
    ei = 3
    for k in range(m):
        out_deg[nums[ei + 3 * k]] += 1
    offsets = [0] * (n + 1)
    acc = 0
    for i in range(n):
        acc += out_deg[i]
        offsets[i + 1] = acc
    targets = [0] * m
    weights = [0] * m
    cursor = offsets[:-1][:]
    for k in range(m):
        u = nums[ei + 3 * k]
        p = cursor[u]
        targets[p] = nums[ei + 3 * k + 1]
        weights[p] = nums[ei + 3 * k + 2]
        cursor[u] = p + 1

    # Group queries by source; cache repeated (s, t) pairs.
    qi = ei + 3 * m
    by_src = {}
    for idx in range(q):
        s = nums[qi + 2 * idx]
        t = nums[qi + 2 * idx + 1]
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, idx)]
        else:
            lst.append((t, idx))

    ans = [-1] * q
    dist = [-1] * n  # -1 = unvisited; distances are always >= 0
    wanted = bytearray(n)  # 1 = this source still needs the node settled
    touched = []
    want_list = []
    push = heappush
    pop = heappop
    off = offsets
    tgt = targets
    wgt = weights

    for s, qlist in by_src.items():
        # Distinct targets still needed for this source.
        remaining = 0
        for t, _ in qlist:
            if not wanted[t]:
                wanted[t] = 1
                want_list.append(t)
                remaining += 1
        # Dijkstra from s, stopping once every asked target is settled.
        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if wanted[u]:
                wanted[u] = 0
                remaining -= 1
                if not remaining:
                    break
            o0 = off[u]
            o1 = off[u + 1]
            nxt = d
            for p in range(o0, o1):
                v = tgt[p]
                nd = nxt + wgt[p]
                dv = dist[v]
                if dv < 0 or nd < dv:
                    if dv < 0:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, idx in qlist:
            dv = dist[t]
            ans[idx] = dv if dv >= 0 else -1
        # Reset only the nodes this source touched.
        for u in touched:
            dist[u] = -1
        touched.clear()
        for t in want_list:
            wanted[t] = 0
        want_list.clear()

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
