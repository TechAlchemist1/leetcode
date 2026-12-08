class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        # prefix sum + map
        # sliding windows 

        l = 0
        count = 0
        runningSum = 0
        for r in range(len(arr)):
            # case where we hit the size limit we want to move our left by
            # one
            size = (r-l) + 1
            if size > k:
                runningSum -= arr[l]
                l+=1
                size -= 1
            
            # add one to the running sum
            runningSum += arr[r]
            # check condition 
            average = runningSum // size
            if size == k and average >= threshold:
                count += 1
        return count
                


            