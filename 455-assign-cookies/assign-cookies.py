class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        greed = sorted(g)
        size = sorted(s)

        i,j = 0,0
        count = 0
        while i < len(greed) and j < len(size):
            # if it matches the gread factor
            if greed[i] <= size[j]:
                i+=1
                j+=1
                count += 1
            else:
                j+=1
        
        # at this point we either have looped through all the children or have ran 
        # out of cookies and can safely return

        return count
