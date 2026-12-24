from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # dfs cycle detection algorithm,
        # to detect cycle keep current path and check
        # We dont need a gloabl seen set because we are directed graph
        # meaning 
        '''
        Optimization: To optimize the search we can have a seen set, ie traversing
        this path any further would return true simply skip it, the seen set is a
        global variable used accross all dfs instances and runs
        '''
        graph = defaultdict(list)
        for u,v in prerequisites:
            graph[v].append(u)
        optimize = set()
        def dfs(node,path):
            if node in path:
                # we have a cycle
                return False
            if node in optimize:
                return True

            newPath = path.copy()
            newPath.add(node)
            for nei in graph[node]:
                if not dfs(nei,newPath):
                    return False
                optimize.add(node)
            return True
        
        # loop over all starting points
        for i in range(numCourses):
            if not dfs(i,set()):
                return False
        
        return True