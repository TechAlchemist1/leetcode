class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        # make of num to letter? 

        # find all the possible combinations of len digit 
        # 

        dic = { "2":["a","b","c"],"3":["d","e","f"],"4":["g","h","i"],"5":["j","k","l"],
                "6":["m","n","o"],"7":["p","q","r","s"],"8":["t","u","v"],
                "9":["w","x","y","z"]}
       
        def dfs(digit) -> list[str]:
            if len(digit) == 0:
                return ['']
            # find n - 1
            allComboWofirst = dfs(digit[1:]) # []
            # add my self to it and return the sol
            firstDigit = digit[0]
            # find all the letters the digit can be
            allLetters = dic[firstDigit]
            # now for each letter in all letter add it to all combo
            # and aadd to sol
            ans = []
            for letter in allLetters:
                for word in allComboWofirst:
                    ans.append(letter + word)
            return ans

        return dfs(digits)



            