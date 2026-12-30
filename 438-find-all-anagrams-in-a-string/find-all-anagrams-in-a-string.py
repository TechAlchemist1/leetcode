class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        # find the bigger one of the tho 
        if len(s) == len(p):
            largerString = s
            smallerString = p
        elif len(s) > len(p):
            largerString = s
            smallerString = p
        else:
           return []
        # now convert the smaller one into a frq counter 
        arr = [0] * 26
        arr1 = [0] * 26
        
        for ch in smallerString:
            arr[ord(ch) - ord('a')] += 1
        
        # now we do a sliding windows of size len(smaller)
        res = []
        r = 0
        for l in range(len(largerString)):
            # increase the size until we hit the len 
            while r < len(largerString) and (r-l) < len(smallerString):
                arr1[ord(largerString[r]) - ord('a')] += 1
                r += 1

            # We have a window of words
            # [0,1,1] and [1,2,1]
            if arr == arr1:
                res.append(l)
            
            arr1[ord(largerString[l]) - ord('a')]-=1

        return res
        
