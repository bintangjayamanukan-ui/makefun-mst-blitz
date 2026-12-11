"""Minimum Spanning Tree solver (Kruskal + union-find).

Reads the single *.in file found in the input directory (default /input,
overridable with MST_INPUT_DIR for local testing) and writes the total
weight of a minimum spanning tree, or -1 when the graph is not connected,
to <id>.out in the output directory (default /output, overridable with
MST_OUTPUT_DIR). Standard input is not read and nothing is printed:
the grader reads only the output file.
"""

import os
from glob import glob


def solve() -> None:
    in_dir = os.environ.get("MST_INPUT_DIR", "/input")
    out_dir = os.environ.get("MST_OUTPUT_DIR", "/output")

    files = glob(os.path.join(in_dir, "*.in"))
    in_path = files[0]
    stem = os.path.splitext(os.path.basename(in_path))[0]

    with open(in_path, "rb") as fh:
        data = fh.read().split()

    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]

    if n == 1:
        total = 0
    else:
        # Edges as (weight, u, v) triples, built with C-level zip/slicing.
        # nums layout: [n, m, u0, v0, w0, u1, v1, w1, ...]
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n

        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            # find(u) and find(v) with path halving, inlined to avoid
            # a function call per edge; u and v become their roots.
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
        if taken != need:
            total = -1

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    solve()
