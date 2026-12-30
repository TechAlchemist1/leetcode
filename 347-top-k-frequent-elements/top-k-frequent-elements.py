import heapq
from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # convert counts to nums 
        dic = defaultdict(int)
        for num in nums:
            dic[num] += 1
        print("occ", dic)
        # make an array
        arr = []
        for ke,v in dic.items():
            arr.append((v,ke))
        print("arr occ", arr)
        heap = []
        # use a min heap where smallest is at top 

        for i in range(len(arr)):
            num = arr[i]
            heapq.heappush(heap,num)
            if len(heap) > k:
                heapq.heappop(heap)
        
        print(heap)
        ans = []
        for c,n in heap:
            ans.append(n)
        return ans