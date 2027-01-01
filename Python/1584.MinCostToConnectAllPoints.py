class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = [False] * n
        min_heap = [(0, 0)]  # (cost, point_index)
        total_cost = 0
        edges_used = 0

        while edges_used < n:
            cost, point_index = heapq.heappop(min_heap)
            if visited[point_index]:
                continue
            visited[point_index] = True
            total_cost += cost
            edges_used += 1

            for next_point_index in range(n):
                if not visited[next_point_index]:
                    next_cost = abs(points[point_index][0] - points[next_point_index][0]) + abs(points[point_index][1] - points[next_point_index][1])
                    heapq.heappush(min_heap, (next_cost, next_point_index))
        return total_cost