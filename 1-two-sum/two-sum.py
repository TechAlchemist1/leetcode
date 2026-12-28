from sortedcontainers import SortedDict

class Solution:
    def twoSum(self, nums, target):
        dic = defaultdict(int)

        for i in range(len(nums)):
            co = target - nums[i]
            if co in dic and dic[co] != i:
                return [i,dic[co]]
            else:
                dic[nums[i]] = i
        
        return [-1,-1]