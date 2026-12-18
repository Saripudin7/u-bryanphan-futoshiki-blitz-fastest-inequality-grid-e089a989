# SPDX-License-Identifier: MIT
"""Futoshiki Blitz: fastest inequality grid solver (make.fun).

Reads the batch from the single file in /input and writes the solved
grids to /output/<id>.out. Each puzzle keeps a bitmask domain per cell;
propagation removes a placed value from its row/column peers and carries
inequality bounds through still-empty cells (a cell that must be smaller
than another caps that other cell from below, and vice versa). Search
branches on the smallest remaining domain (MRV), so the unique solution
is found with almost no backtracking.
"""

import os
import sys


_PEERS = {}


def _peers_for(n):
    """Row/column peers per cell, built once per board size per batch."""
    peers = _PEERS.get(n)
    if peers is None:
        peers = [[] for _ in range(n * n)]
        for r in range(n):
            row = [r * n + c for c in range(n)]
            for i in row:
                peers[i].extend(j for j in row if j != i)
        for c in range(n):
            col = [r * n + c for r in range(n)]
            for i in col:
                peers[i].extend(j for j in col if j != i)
        _PEERS[n] = peers
    return peers


def solve(n, grid, cons):
    """grid: flat list of givens (0 = empty); cons: (a, b) with a < b."""
    cells = n * n
    full = (1 << n) - 1
    peers = _peers_for(n)
    # ineq[i] holds (other, i_is_smaller) pairs.
    ineq = [[] for _ in range(cells)]
    for a, b in cons:
        ineq[a].append((b, True))
        ineq[b].append((a, False))

    def propagate(dom, queue):
        inqueue = bytearray(cells)
        for i in queue:
            inqueue[i] = 1
        head = 0
        while head < len(queue):
            i = queue[head]
            head += 1
            inqueue[i] = 0
            d = dom[i]
            if d == 0:
                return False
            if d & (d - 1) == 0:  # placed: peers lose this value
                keep = full ^ d
                for p in peers[i]:
                    nd = dom[p] & keep
                    if nd != dom[p]:
                        if nd == 0:
                            return False
                        dom[p] = nd
                        if not inqueue[p]:
                            inqueue[p] = 1
                            queue.append(p)
            for other, i_smaller in ineq[i]:
                if i_smaller:
                    # other > min(i): drop values <= min(i) from other.
                    low = (d & -d).bit_length()  # min value of i
                    mask = full & ~((1 << low) - 1)
                else:
                    # other < max(i): drop values >= max(i) from other.
                    high = d.bit_length()  # max value of i
                    mask = (1 << (high - 1)) - 1
                nd = dom[other] & mask
                if nd != dom[other]:
                    if nd == 0:
                        return False
                    dom[other] = nd
                    if not inqueue[other]:
                        inqueue[other] = 1
                        queue.append(other)
        return True

    def search(dom):
        # Branch on the smallest domain with more than one value.
        best = -1
        best_size = n + 1
        for i, d in enumerate(dom):
            size = d.bit_count()
            if 1 < size < best_size:
                best = i
                best_size = size
                if size == 2:
                    break
        if best < 0:
            return dom
        d = dom[best]
        while d:
            bit = d & -d
            d ^= bit
            nd = dom[:]
            nd[best] = bit
            if propagate(nd, [best]):
                solved = search(nd)
                if solved is not None:
                    return solved
        return None

    dom = [(1 << (v - 1)) if v else full for v in grid]
    if not propagate(dom, list(range(cells))):
        return None
    solved = search(dom)
    return [d.bit_length() for d in solved]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    pos = 0
    t = data[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = data[pos]
        k = data[pos + 1]
        pos += 2
        grid = data[pos:pos + n * n]
        pos += n * n
        cons = []
        for _ in range(k):
            r1, c1, r2, c2 = data[pos:pos + 4]
            pos += 4
            cons.append((r1 * n + c1, r2 * n + c2))
        solved = solve(n, grid, cons)
        for r in range(n):
            out_lines.append(" ".join(map(str, solved[r * n:(r + 1) * n])))
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w", newline="\n") as f:
        f.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
