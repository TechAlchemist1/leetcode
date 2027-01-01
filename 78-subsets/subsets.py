class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        '''
        [1,2] ->  [[1,2][2],[1],[]] -> make a copy and add one adn add og
        '''
        def sub(index) -> list[list[int]]:
            if index >= len(nums):
                return [[]]
            
            subNoFirst = sub(index + 1) # [[]]  whatever values withput the first char
            ans = []
            first = nums[index]
            for subz in subNoFirst:
                copy = subz.copy()
                copy.append(first)
                ans.append(copy)

            anss = ans +  subNoFirst

            return anss
        
        return sub(0)
