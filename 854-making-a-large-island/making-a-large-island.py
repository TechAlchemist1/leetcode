from collections import defaultdict
class Solution:
    def largestIsland(self, grid: list[list[int]]) -> int:
        # 1.) Make island by number and find the size of it add to a map

        def dfs(i,j,n):
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]):
                return 0
            if (i,j) in seen:
                return 0

            if grid[i][j] == 0:
                return 0
            
            seen.add((i,j))
            grid[i][j] = n

            size = 1 + dfs(i+1,j,n) + dfs(i-1,j,n) + dfs(i,j+1,n) + dfs(i,j-1,n)

            return size
        
        dic = {}
        n = 2
        seen = set()
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1: 
                    size = dfs(i,j,n)
                    dic[n] = size
                    seen = set()
                    n+=1
        
        
        # all grids are marked and we have sizes now find all 0s and look up down left right and return max
        ans = 0
        dirc = [(1,0),(0,1),(-1,0),(0,-1)]
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 0:
                    # loop over and find all the positions 
                    currAns = 1
                    seen = set()
                    for di , dj in dirc:
                        ni,nj = i + di, j + dj
                        if ni < 0 or nj < 0 or ni >= len(grid) or nj >= len(grid[ni]):
                            continue
                        if grid[ni][nj] == 0:
                            continue
                        if (grid[ni][nj]) in seen:
                            continue
                        seen.add(grid[ni][nj])
                        currAns +=  dic[grid[ni][nj]]
                    ans = max(ans,currAns)
        if ans == 0:
            return len(grid) * len(grid[0])
        return ans 
        
        
        