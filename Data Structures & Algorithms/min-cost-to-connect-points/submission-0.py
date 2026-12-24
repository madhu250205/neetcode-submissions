class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n <= 1:
            return 0

        min_dist = [float('inf')] * n
        min_dist[0] = 0
        visited = [False] * n
        total_cost = 0

        for _ in range(n):
            # 1. Pick the unvisited point with the smallest distance to the MST
            curr = -1
            curr_dist = float('inf')
            for i in range(n):
                if not visited[i] and min_dist[i] < curr_dist:
                    curr_dist = min_dist[i]
                    curr = i

            # 2. Add it to the MST
            visited[curr] = True
            total_cost += curr_dist

            # 3. Update best connection costs for remaining unvisited points
            x1, y1 = points[curr]
            for nxt in range(n):
                if not visited[nxt]:
                    x2, y2 = points[nxt]
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    if dist < min_dist[nxt]:
                        min_dist[nxt] = dist

        return total_cost