class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        color = [0] * numCourses
        result = []
        adj = [[] for _ in range(numCourses)]

        for u, v in prerequisites:
            adj[u].append(v)

        def dfs(node):
            color[node] = 1

            for n in adj[node]:
                if color[n] == 1:
                    return False
                if color[n] == 0 and not dfs(n):
                    return False

            color[node] = 2
            result.append(node)
            return True
                    
        
        for i in range(numCourses):
            if color[i] == 0 and not dfs(i):
                return []

        return result