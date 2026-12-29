class Solution:
    def simplifyPath(self, path: str) -> str:
        # Loop backwards and use a stack to help determine the words to add or not 
        stk = []
        newPath = path.split("/")
        
        for i in range(len(newPath)-1,-1,-1):
            print(stk)
            # before inserting check if the last value was a skip
            # skip it do not add
            if newPath[i] == "." or newPath[i] == "":
                continue
            
            if stk and stk[-1] == ".." and newPath[i] != "..":
                # skip and pop
                stk.pop()
                continue
            
            # we can add it, before adding check for 2 conditions, 1st condition is if its a single . or is "" if so
            
            # we can add all other words
            stk.append(newPath[i])
        
        # build string backwards 
        ans = "/"
        while stk:
            word = stk.pop()
            if word == "..":
                continue
            ans += str(word)
            ans += "/"
        
        if len(ans) == 1:
            return "/"
        
        return ans[0:len(ans)-1]