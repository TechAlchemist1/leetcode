from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # one if its neg 1 then its a disconnected graph
        
        def bfs(startNodes,fresh):
            q = deque(startNodes)
            seen = set()
            dirc = [(1,0),(0,1),(-1,0),(0,-1)]
            flipped = 0
            ans = 0
            while q:
                i,j,d = q.popleft()
                # bounds check
                if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]):
                    continue
                if grid[i][j] == 0:
                    continue
                if (i,j) in seen:
                    continue
                    
                seen.add((i,j))
                if grid[i][j] == 1:
                    flipped += 1
                    grid[i][j] = 1

                ans = max(ans,d)

                for di,dj in dirc:
                    ni,nj = i + di, j + dj
                    q.append((ni,nj,d+1))
            
            print(fresh,flipped)
            if flipped == fresh:
                return ans
            return -1
        

        position = []
        freshOranges = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    position.append((i,j,0))
                if grid[i][j] == 1:
                    freshOranges += 1

        return bfs(position,freshOranges)