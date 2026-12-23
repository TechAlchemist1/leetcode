class Solution:
    def shortestBridge(self, grid: list[list[int]]) -> int:
        # Pick one of the graphs as a starting point convert to 0s
        # and from all of the bfs out and first one to 
        # TO FIND THE ENDGES A SIMPLE AND ELIGENT WAY WOULD BE TO SIMPLY TRaverse the edge water nodes of 
        # like lwk you can even find a special case if im water then im for sure a boundry so loop over them

        starts = []
        seen = set()
        def dfs(i,j):
            
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]):
                return
            
            if (i,j) in seen:
                return

            if grid[i][j] == 0:
                starts.append((i,j,1))
                return
            
            seen.add((i,j))

            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)
        
        def bfs(start):
            visited = set()
            q = deque(start)
            dirc = [(1,0),(0,1),(-1,0),(0,-1)]
            ans = 100000
            while q:
                i,j,d = q.popleft()
                
                for di,dj in dirc:
                    ni,nj = i + di , j + dj
                    if ni < 0 or nj < 0 or ni >= len(grid) or nj >= len(grid[0]):
                        continue
                    if (ni,nj) in seen:
                        continue
                    
                    if (ni,nj) in visited:
                        continue
                    
                    visited.add((ni,nj))
                    if grid[ni][nj] == 1:
                        ans = min(ans,d+1)
                    q.append((ni,nj,d+1))
            return ans
        
        ran = False
        for i in range(len(grid)):
            if ran == True:
                break
            for j in range(len(grid[i])):
                if grid[i][j] == 1 and (i,j) not in seen:
                    dfs(i,j)
                    ran = True
                    break
            
                
        
        return bfs(starts) - 1
                    
        