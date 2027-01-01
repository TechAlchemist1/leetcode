class Solution:
    def partition(self, s: str) -> list[list[str]]:
                
        def isPal(word):
            if len(word) <= 1:
                return True
            if word[0] != word[-1]:
                return False
            rest = isPal( word[1:len(word)-1] )

            return rest
        def part(index):
            if index >= len(s):
                return [[]]

            ansNoFirst = part(index + 1)
            sol = []
            first = s[index]
            for word in ansNoFirst:
                sol.append([first] + word)                    # separate
                if word:
                    sol.append([first + word[0]] + word[1:])  # join
            return sol

        ans = []
        for way in part(0):
            if all(isPal(piece) for piece in way):
                ans.append(way)
        return ans


        
        return part(0)

