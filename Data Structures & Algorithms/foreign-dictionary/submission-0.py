from collections import defaultdict, deque
from typing import List


class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {ch: set() for word in words for ch in word}
        in_degree = {ch: 0 for ch in adj}

        # Build directed edges from adjacent word pairs
        for w1, w2 in zip(words, words[1:]):
            min_len = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                return ""
            for c1, c2 in zip(w1, w2):
                if c1 != c2:
                    if c2 not in adj[c1]:
                        adj[c1].add(c2)
                        in_degree[c2] += 1
                    break

        # Kahn's algorithm for topological ordering
        queue = deque([ch for ch, deg in in_degree.items() if deg == 0])
        order = []

        while queue:
            ch = queue.popleft()
            order.append(ch)
            for nxt in adj[ch]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    queue.append(nxt)

        if len(order) != len(adj):
            return ""

        return "".join(order)