import heapq
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        start = ( 0,(0,0))
        heap = [start]
        
        processed = {}
        dirc = [(-1,0),(0,-1),(0,1),(1,0)]

        while heap:
            cost,node = heapq.heappop(heap)
            if node == (len(heights)-1 , len(heights[0])-1):
                return cost
            
            if node in processed:
                continue
            processed[node] = cost

            for di , dj in dirc:
                ni , nj = node[0] + di, node[1] + dj
                # avoid bound error for look ups
                if ni < 0 or nj < 0 or ni >= len(heights) or nj >= len(heights[ni]):
                    continue
                
                costDiff = abs( heights[node[0]][node[1]] - heights[ni][nj] )
                newDist = max (costDiff ,  cost)
                heapq.heappush(heap,  (newDist,(ni,nj))   )

        return -1 
        