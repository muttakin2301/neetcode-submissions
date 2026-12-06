class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        color = [0] * numCourses
        adj = defaultdict(list)

        for u, v in prerequisites:
            adj[u].append(v)

        def dfs(node):
            print(node)
            color[node] = 1
            
            if node in adj:
                for n in adj[node]:
                    if color[n] == 1:
                        return False
                    if color[n] == 0 and not dfs(n):
                        return False
                
            color[node] = 2

            return True

        for n, lst in adj.items():
            if color[n] == 0 and not dfs(n):
                return False

        return True