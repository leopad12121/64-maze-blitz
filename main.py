# 64-Maze Blitz: fast exact shortest-path solver.
#
# Algorithm: bit-parallel breadth-first search.  Each maze is packed into
# one Python int: one bit per cell, rows laid out end to end with a guard
# column of walls on each side (row stride W = C + 2), so a shift by 1 can
# never wrap from one row into the next.  One BFS layer is then a handful
# of big-int shifts/ors/ands over the whole grid at once:
#     new = ((f << 1) | (f >> 1) | (f << W) | (f >> W)) & rem
# where rem is the still-unvisited open cells (rem ^= new each layer, since
# new is always a subset of rem).  Two layers are expanded per loop trip
# to halve the interpreter overhead.  A wall-free maze -- or one whose
# interior rows are all open with S and E inside -- is answered in O(1)
# by the Manhattan distance.  Standard library only, no network, no I/O
# besides the task's files.  Reads /input/<id>.in and writes
# /output/<id>.out; falls back to stdin/stdout when no .in file is
# mounted (the listing's sample check).

import os
import sys

_TR = bytes.maketrans(b".#SE", b"1001")


def solve(data):
    toks = data.split()
    if not toks:
        return ""
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        rows = toks[idx:idx + r]
        idx += r
        w = c + 2
        full_row = (1 << c) - 1
        op = 0
        sr = sc = er = ec = -1
        all_open = True
        inner_open = True
        for ri, row in enumerate(rows):
            m = int(row.translate(_TR), 2)
            if m != full_row:
                all_open = False
                if 0 < ri < r - 1:
                    inner_open = False
            op = (op << w) | (m << 1)
            j = row.find(b"S")
            if j >= 0:
                sr, sc = ri, j
            j = row.find(b"E")
            if j >= 0:
                er, ec = ri, j
        if all_open or (inner_open and 0 < sr < r - 1 and 0 < er < r - 1
                        and 0 < sc < c - 1 and 0 < ec < c - 1):
            out.append(str(abs(sr - er) + abs(sc - ec)))
            continue
        # Bit index of cell (ri, ci): (r - 1 - ri) * w + (c - ci).
        sb = 1 << ((r - 1 - sr) * w + (c - sc))
        eb = 1 << ((r - 1 - er) * w + (c - ec))
        rem = op & ~sb
        f = sb
        d = 0
        ans = -1
        while f:
            d += 1
            nf = ((f << 1) | (f >> 1) | (f << w) | (f >> w)) & rem
            if nf & eb:
                ans = d
                break
            rem ^= nf
            if not nf:
                break
            d += 1
            f = ((nf << 1) | (nf >> 1) | (nf << w) | (nf >> w)) & rem
            if f & eb:
                ans = d
                break
            rem ^= f
        out.append(str(ans))
    return "\n".join(out) + "\n"


def main():
    in_path = None
    try:
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                in_path = "/input/" + name
                break
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/" + os.path.basename(in_path)[:-3] + ".out"
        with open(out_path, "w") as fh:
            fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
