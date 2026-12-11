class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        # the pivot index is where we split off between the two
        # left and right halves need to be equal

        prefix = 0
        total = sum((nums))
        for i in range(len(nums)):
            # Prev + curr 
            prefix += nums[i]
            leftSum = prefix - nums[i]
            rightSum = total - leftSum - nums[i]
            
            if leftSum == rightSum:
                return i
        
        return -1
        