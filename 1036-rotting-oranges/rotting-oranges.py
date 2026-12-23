from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        
        # this way we will use a seens array

        def bfs(start,tc):
            q = deque(start)
            dirc = [(0,1),(1,0),(-1,0),(0,-1)]
            flipped = 0
            ans = 0
            #seen = set()
            while q:
                i,j,d = q.popleft()
                # if (i,j) in seen:
                #     continue
                # seen.add((i,j)) 
                ans = max(ans,d)
                for di,dj in dirc:
                    ni,nj = i + di, dj + j
                    if ni < 0 or nj < 0 or ni>= len(grid) or nj >= len(grid[ni]):
                        continue
                    if grid[ni][nj] == 0:
                        continue
                    if grid[ni][nj] == 2:
                        continue
                    flipped += 1
                    grid[ni][nj] = 2
                    q.append((ni,nj,d+1))

            if flipped == tc:
                return ans

            return -1    


        fs = 0
        positions = []
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    positions.append((i,j,0))
                if grid[i][j] == 1:
                    fs += 1
        
        return bfs(positions,fs)