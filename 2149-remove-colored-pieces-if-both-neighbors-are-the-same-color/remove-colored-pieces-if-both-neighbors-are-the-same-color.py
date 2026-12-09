class Solution:
    def winnerOfGame(self, colors: str) -> bool:
        aCount = 0
        bCount = 0
        for i in range(1,len(colors) - 1):
            if colors[i] == colors[i- 1] == colors[i + 1]:
                if colors[i] == "A":
                    aCount += 1
                else:
                    bCount += 1
        

        return aCount > bCount