class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # 3  2 3 -> what if every number was duplicated
        # 10 - 8 = 2

        # sum if every number was duplicated - current sum -> one that is missing

        duplicated = 2 * (sum(set(nums)))
        
        return duplicated - sum(nums)
