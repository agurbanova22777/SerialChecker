import sys
from collections import defaultdict, deque


def main():
    tx_id = -1
    ops_by_item = defaultdict(list)

    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        if line == "T":
            tx_id += 1
            continue

        time_part, op_part = line.split(",", 1)
        t = int(time_part.strip())
        op_part = op_part.strip()
        lpar = op_part.index("(")
        rpar = op_part.rindex(")")
        op_type = op_part[:lpar].strip().upper()
        item = op_part[lpar + 1 : rpar].strip()
        is_write = op_type.startswith("W")
        ops_by_item[item].append((t, tx_id, is_write))

    num_tx = tx_id + 1
    adj = [set() for _ in range(num_tx)]

    for ops in ops_by_item.values():
        ops.sort(key=lambda x: x[0])
        n = len(ops)
        for i in range(n):
            t1, u, w1 = ops[i]
            for j in range(i + 1, n):
                t2, v, w2 = ops[j]
                if u != v and t1 < t2 and (w1 or w2):
                    adj[u].add(v)

    indegree = [0] * num_tx
    for u in range(num_tx):
        for v in adj[u]:
            indegree[v] += 1

    q = deque(i for i in range(num_tx) if indegree[i] == 0)
    visited = 0
    while q:
        u = q.popleft()
        visited += 1
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)

    print(1 if visited == num_tx else 0)


if __name__ == "__main__":
    main()