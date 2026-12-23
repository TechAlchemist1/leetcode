class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        def dfs(node):
            i,j = node
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]):
                return 
            
            if grid[i][j] == "0":
                return
            
            if node in seen:
                return
            seen.add(node)
            grid[i][j] = "1"
            # dfs out as par as possible

            dfs((i+1,j))
            dfs((i-1,j))
            dfs((i,j+1))
            dfs((i,j-1))
        
        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if (i,j) not in seen and grid[i][j] == "1":
                    ans += 1
                    dfs((i,j))
        return ans