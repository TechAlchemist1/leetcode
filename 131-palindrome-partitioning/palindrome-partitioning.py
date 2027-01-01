class Solution:
    def partition(self, s: str) -> list[list[str]]:
        
        def part(index) -> list[list[int]]:
            if index >= len(s):
                return [[]]

            sol = []
            for end in range(index + 1, len(s)+1):
                first = s[index:end]
                if isPal(first):
                    ansNoFirst = part(end)
                    for word in ansNoFirst:
                        sol.append([first] + word)
                
            
            return sol


        def isPal(word):
            if len(word) <= 1:
                return True
            if word[0] != word[-1]:
                return False
            rest = isPal( word[1:len(word)-1] )

            return rest
        
        return part(0)

