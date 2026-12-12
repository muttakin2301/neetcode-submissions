class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        distance = [[-1] * cols for _ in range(rows)]

        print(distance)

        queue = deque()
        visited = set()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    queue.append((i, j))
                    distance[i][j] = 0
                    visited.add((i, j))

        while queue:
            r, c = queue.popleft()

            for u, v in directions:
                nr, nc = r + u, c + v

                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in visited:
                    queue.append((nr, nc))
                    distance[nr][nc] = distance[r][c] + 1
                    visited.add((nr, nc))

        print(distance)

        maxdis = 0
        print(rows, cols)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and distance[i][j] == -1:
                    return -1
                maxdis = max(maxdis, distance[i][j])

        return maxdis