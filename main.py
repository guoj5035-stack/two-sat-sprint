"""Fast 2-SAT batch solver for make.fun's 64-Instance 2-SAT Sprint.

Reads the single .in file in /input, writes SAT/UNSAT per instance to
/output/<id>.out. Algorithm: implication graph + recursive Tarjan SCC with
UNSAT early exit the moment an SCC closes containing both literals of one
variable; tautological clauses (a, -a) are skipped while building.
"""

import os
import sys

sys.setrecursionlimit(1000000)


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    pos = 1
    out = []
    append_out = out.append
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        graph = [[] for _ in range(2 * n)]
        end = pos + 2 * m
        while pos < end:
            a = nums[pos]
            b = nums[pos + 1]
            pos += 2
            if a == -b:
                continue
            ia = 2 * a - 2 if a > 0 else -2 * a - 1
            ib = 2 * b - 2 if b > 0 else -2 * b - 1
            graph[ia ^ 1].append(ib)
            if ia != ib:
                graph[ib ^ 1].append(ia)
        append_out("SAT" if satisfiable(graph, n) else "UNSAT")
    return ("\n".join(out) + "\n").encode()


def satisfiable(graph, n):
    size = 2 * n
    index = [-1] * size
    low = [0] * size
    comp = [-1] * size
    on_stack = bytearray(size)
    stack = []
    state = [0, 0]  # next DFS index, next component id

    def dfs(v, graph=graph, index=index, low=low, comp=comp,
            on_stack=on_stack, stack=stack, state=state):
        index[v] = low[v] = state[0]
        state[0] += 1
        stack.append(v)
        on_stack[v] = 1
        for w in graph[v]:
            iw = index[w]
            if iw < 0:
                if not dfs(w):
                    return False
                if low[w] < low[v]:
                    low[v] = low[w]
            elif on_stack[w] and iw < low[v]:
                low[v] = iw
        if low[v] == index[v]:
            cid = state[1]
            state[1] = cid + 1
            while True:
                w = stack.pop()
                on_stack[w] = 0
                comp[w] = cid
                if comp[w ^ 1] == cid:
                    return False
                if w == v:
                    break
        return True

    for v in range(size):
        if index[v] < 0 and not dfs(v):
            return False
    return True


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    if os.path.isdir(in_dir):
        for entry in sorted(os.listdir(in_dir)):
            if entry.endswith(".in"):
                name = entry
                break
    if name is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
