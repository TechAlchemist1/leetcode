class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        # This is a binary thing either we had a tiring day or we did not
        # no need to have other numbers, then the question becomes
        # longest substring where num of 1's > num of 0's 
        # we can make the check evern easier 1 for good day -1 for bad, so when
        # we get the subarry if positive we know it was valid

        # so the question becomes longest positive sub array 

        # Example
        # [9,9,6,0,6,6,9] -> [1,1,-1,-1,-1,-1,1] -> [1,1,-1] 
        
        newArr = []
        
        for hour in hours:
            if hour > 8:
                newArr.append(1)
            else:
                newArr.append(-1)
        
        # now we find the longest sub array that is > 0
        # answer is (currState - prevState = desired state) currPrefix - prevPrefix > 0
        # key -> currPrefix - prev
        # [-1,-1,1,1] prefix = 0 prev = {-1,-2,-1}
        # HOW DO I PUT ALL VALID KEYS IN SAME BUCKETTT!!
        # hask if prefix == prev key but that only gives base line we want smaller prev
        # no matter what all i see is looping??

        longest = float('-inf')
        myMap = {0:-1} 
        prefix = 0
        for i in range(len(newArr)):
            prefix += newArr[i]
            if prefix > 0:
                longest = max(longest,i+1)
                continue
            # does the map contain prefix - 1
            isValid = True if prefix - 1 in myMap else False
            if isValid:
                # check the lengths and find the longest 
                length = i - myMap[prefix - 1]
                longest = max(longest,length)
            # add the prefix
            if prefix not in myMap:
                myMap[prefix] = i
        
        if longest == float('-inf'):
            return 0
        return longest
