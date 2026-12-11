# Minimum Spanning Tree Blitz — exact MST total (Kruskal + union-find).
#
# Reads the single graph file in /input/<id>.in, writes the MST total (or -1
# when the graph is disconnected) to /output/<id>.out. Standard input and
# standard output are not used. Python 3.13 standard library only.
#
# Input: first line "n m", then m lines "u v w" (0-based vertices,
# 0 <= w < 2**62). Loops and repeated edges may appear; weights are exact
# integers and the total may exceed 2**63.
import os

def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    vals = list(map(int, data.split()))
    n = vals[0]
    m = vals[1]
    if n == 1:
        ans = 0
    else:
        us = vals[2::3]
        vs = vals[3::3]
        ws = vals[4::3]
        edges = list(zip(ws, us, vs))
        edges.sort()
        par = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                par[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-2] + "out", "w") as f:
        f.write(str(ans) + "\n")

main()
