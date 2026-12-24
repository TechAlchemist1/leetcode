from collections import defaultdict
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        # deadahh do topo sort and return
        graph = defaultdict(list)
        for u,v in prerequisites:
            graph[v].append(u)
        visited = set()
        res = []
        def dfs(node,path):
            # check for cycle 
            if node in visited:
                return True
            if node in path:
                return False
            newPath = path.copy()
            newPath.add(node)

            for nei in graph[node]:
                if not dfs(nei,newPath):
                    return False
                #res.append(node)
            if node not in visited:
                res.append(node)    
                visited.add(node)
            return True
        ans = True
        
        for i in range(numCourses):
            # optimization for tle and prevents repeat appends in our res
            if i in visited:
                continue
            ans = ans and dfs(i,set())
        
        if ans == False:
            return []
        return res[::-1]
        

