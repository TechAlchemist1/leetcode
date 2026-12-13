class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        # convert to ones and 0s so the problem statement is smaller, now its find 
        # longest sub array with sum greater than 0

        arr = []
        for hour in hours:
            if hour > 8:
                arr.append(1)
            else:
                arr.append(-1)
        
        myMap = {0:-1}
        longest = float('-inf')
        prefix = 0

        for i in range(len(arr)):
            prefix += arr[i]
            # check if current arr is valid
            if prefix > 0:
                longest = max(i+1,longest)
            else:
                # we need to find a sub array that we can subtract
                if prefix - 1 in myMap:
                    length = i - myMap[prefix-1]
                    longest = max(longest,length)

                # now we add to the map
                if  prefix  not in myMap:
                    myMap[prefix] = i
        if longest == float('-inf'):
            return 0
        return longest
