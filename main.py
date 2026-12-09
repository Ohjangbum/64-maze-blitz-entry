import sys
import os


def solve_all(data):
    """data: bytes of the whole batch. Returns list of answer ints."""
    toks = data.split()
    t = int(toks[0])
    p = 1
    out = []
    for _ in range(t):
        r = int(toks[p])
        c = int(toks[p + 1])
        p += 2
        rows = toks[p:p + r]
        p += r
        out.append(solve_maze(rows, r, c))
    return out


def solve_maze(rows, R, C):
    """Bidirectional BFS, exact. One int list encodes both distances:
    d[v] = 0 unvisited; d[v] > 0 means S-distance d[v]-1;
    d[v] < 0 means E-distance -d[v]-1."""
    W = C + 2
    g = bytearray(b'#' * ((R + 2) * W))
    s = -1
    e = -1
    for i in range(R):
        row = rows[i]
        base = (i + 1) * W + 1
        g[base:base + C] = row
        j = row.find(b'S')
        if j >= 0:
            s = base + j
        j = row.find(b'E')
        if j >= 0:
            e = base + j
    N = len(g)
    d = [0] * N
    d[s] = 1
    d[e] = -1
    cur_s = [s]
    cur_e = [e]
    while cur_s and cur_e:
        if len(cur_s) <= len(cur_e):
            nxt = []
            ap = nxt.append
            for u in cur_s:
                du = d[u]  # S-distance of u is du-1; neighbour gets du+1
                v = u - 1
                if g[v] != 35:
                    dv = d[v]
                    if dv < 0:
                        return du - dv - 1
                    if dv == 0:
                        d[v] = du + 1
                        ap(v)
                v = u + 1
                if g[v] != 35:
                    dv = d[v]
                    if dv < 0:
                        return du - dv - 1
                    if dv == 0:
                        d[v] = du + 1
                        ap(v)
                v = u - W
                if g[v] != 35:
                    dv = d[v]
                    if dv < 0:
                        return du - dv - 1
                    if dv == 0:
                        d[v] = du + 1
                        ap(v)
                v = u + W
                if g[v] != 35:
                    dv = d[v]
                    if dv < 0:
                        return du - dv - 1
                    if dv == 0:
                        d[v] = du + 1
                        ap(v)
            cur_s = nxt
        else:
            nxt = []
            ap = nxt.append
            for u in cur_e:
                du = d[u]  # E-distance of u is -du-1; neighbour gets du-1
                v = u - 1
                if g[v] != 35:
                    dv = d[v]
                    if dv > 0:
                        return dv - du - 1
                    if dv == 0:
                        d[v] = du - 1
                        ap(v)
                v = u + 1
                if g[v] != 35:
                    dv = d[v]
                    if dv > 0:
                        return dv - du - 1
                    if dv == 0:
                        d[v] = du - 1
                        ap(v)
                v = u - W
                if g[v] != 35:
                    dv = d[v]
                    if dv > 0:
                        return dv - du - 1
                    if dv == 0:
                        d[v] = du - 1
                        ap(v)
                v = u + W
                if g[v] != 35:
                    dv = d[v]
                    if dv > 0:
                        return dv - du - 1
                    if dv == 0:
                        d[v] = du - 1
                        ap(v)
            cur_e = nxt
    return -1


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    data = None
    in_name = None
    try:
        names = os.listdir(in_dir)
        ins = [n for n in names if n.endswith('.in')]
        if len(ins) == 1:
            in_name = ins[0]
            with open(os.path.join(in_dir, in_name), 'rb') as f:
                data = f.read()
    except OSError:
        pass
    if data is None:
        data = sys.stdin.buffer.read()
    ans = solve_all(data)
    text = '\n'.join(str(a) for a in ans) + '\n'
    if in_name is not None:
        out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
        os.makedirs(out_dir, exist_ok=True)
        out_name = in_name[:-3] + '.out'
        with open(os.path.join(out_dir, out_name), 'wb') as f:
            f.write(text.encode())
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()
