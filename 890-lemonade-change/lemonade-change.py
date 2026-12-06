class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        # The greedy approach is to essentially get rid of as 
        # many denominations of 10 as possible, no customer will
        # ever get back a 20 so we dont care for the count of 20

        m = {5:0,10:1,15:2,20:3}
        count = [0] * 4 # 5 10 15

        # possible remainders are 0,5,10,15
        for i in range(len(bills)):
            index = m[bills[i]]
            count[index] += 1
            # we want to give the user as many 10s as possible
            remaining = bills[i] - 5
            # get the num of 10s and 5s if its 10 then give 10 else two
            
            # if remaining is 0
            if remaining == 0:
                continue
            
            # if remaining is 5
            if remaining == 5:
                if count[0] < 1:
                    return False
                count[0] -= 1
            
            # if remaining is 10
            if remaining == 10:
                # 5 x 2 or 10 x 1
                if count[1] >= 1:
                    count[1] -= 1
                    continue
                elif count[0] >= 2:
                    count[0] -= 2
                    continue
                else:
                    return False


            # if remaining is 15
            if remaining == 15:
                # 10 + 5 or 5 5 5
                if count[0] < 1:
                    return False
                #
                if count[1] >= 1:
                    count[0] -= 1
                    count[1] -= 1
                    continue
                elif count[0] >= 3:
                    count[0] -= 3
                    continue

                return False
                    
        

        return True