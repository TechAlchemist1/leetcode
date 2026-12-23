class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        # a method that returns the sum of the connected componenet

        def dfs(i,j):
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]):
                return 0
            if grid[i][j] == 0:
                return 0

            grid[i][j] = 0
            sums = 1 + dfs(i+1,j) + dfs(i-1,j) + dfs(i,j+1) + dfs(i,j-1)

            return sums
        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                ans = max(ans,dfs(i,j))
                print(ans)
        
        return ans