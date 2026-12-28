import heapq
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        '''
            Djikstra: The issue with bfs because we assume the next point is available, we ensure that our graph chooses the right next point
            we want to use a min heap the next valid point is the smallest path FROM the start
        '''
        graph = defaultdict(list)
        for u,v,t in times:
            graph[u].append((t,v))
        
        start = (0,k,k)
        heap = [start]

        sol = {}
        # node , 0 

        while heap:
            cost,src,dst = heapq.heappop(heap)
            if dst in sol:
                continue
            sol[dst] = cost

            for nei in graph[dst]:
                c , newDst = nei
                newCost = c + cost
                heapq.heappush(heap,(newCost,src,newDst))
                
        for i in range(1,n+1):
            if i not in sol:
                sol[i] = -1
        print(sol)
        if -1 in sol.values():
            return -1
        return max(sol.values())


            

