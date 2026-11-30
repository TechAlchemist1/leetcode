from collections import defaultdict
class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        # greedy is essentially how can i make a decision right now, without
        # reducing my ability to make correct choices in future
        myMap = defaultdict(int)
        def minVialble(currentGreed):
            currVialbe = float('inf')
            for size,frq in myMap.items():
                if frq > 0 and size >= currentGreed:
                    currVialbe = min(currVialbe,size)
    
            return currVialbe


        for size in s:
            myMap[size] += 1
        
        # now at each point pick the smallest viable cookie
        count = 0
        for i in range(len(g)):
            # find the min viable cookie for this child 
            viable = minVialble(g[i])
            if viable != float('inf'):
                count+=1
                myMap[viable]-=1
        
        return count