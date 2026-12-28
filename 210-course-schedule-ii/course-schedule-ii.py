class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = defaultdict(list)
        for u,v in prerequisites:
            graph[v].append(u)
        res = []
        visited = set()
        def dfs(node,path):
            if node in visited:
                return True
            
            nonlocal res
            if node in path:
                return False
            newPath = path.copy()
            newPath.add(node)
            for nei in graph[node]:
                if not dfs(nei,newPath):
                    return False
            
            if node not in res:
                res.append(node)
                visited.add(node)
            return True
        
        for i in range(numCourses):
            if i in visited:
                continue
            ans = dfs(i,set())
            if ans == False:
                return []
        
        return res[::-1]
        

                
            