class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        
        # Returns if the word is in grid
        # asks to know if n is in grid check for n-1
       
        def dfs(i,j,n,path) -> True:
            # bounds check and a cycle check, ensure that i dont use the same word
            # several times
            if n >= len(word):
                return True
            
            if i < 0 or j < 0 or i >= len(board) or j >= len(board[i]):
                return False

            # we cant check when we are out of bounds for word

            if board[i][j] != word[n]:
                return False
            
            # if inside the path
            if (i,j) in path:
                return False

            # add myself to the path
            newPath = path.copy()
            newPath.add((i,j))
            
            # check if n-1 is in grid we expect a true to return from these other nodes
            down = dfs(i+1,j,n+1,newPath)
            up   = dfs(i-1,j,n+1,newPath)
            left = dfs(i,j-1,n+1,newPath)
            right= dfs(i,j+1,n+1,newPath)

           # by here we know n-1 worked at one point and i also worked 
            if down or up or left or right:
                return True
            
            return False
        

        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == word[0]:
                    if dfs(i,j,0,set()):
                        return True

        
        return False

            