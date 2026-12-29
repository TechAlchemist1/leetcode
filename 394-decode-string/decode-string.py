class Solution:
    def decodeString(self, s: str) -> str:
        numberStk = []
        numberStk.append("del")
        stringStk = []
        nums = {'1','2','3','4','5','6','7','8','9','0'}
        for i in range(len(s)):
            ch = s[i]
            if ch in nums:
                numberStk.append(ch)
            else:
                # string 
                # char a-z or [
                if ch != '[' and ch != ']':
                    stringStk.append(ch)
                elif ch == '[':
                    stringStk.append(ch)
                    numberStk.append("del")
                elif ch == "]":
                    # ] only char
                    word = ""
                    while stringStk and stringStk[-1] != "[":
                        removed = stringStk.pop()
                        word = removed + word
                    # pop the last closing and find the repeat count
                    stringStk.pop()
                    num = ""
                    # remove final del
                    numberStk.pop()
                    while numberStk and numberStk[-1] != "del":
                        num += numberStk.pop()
                    addBack = ""
                    lop = int(num[::-1])
                    for _ in range(lop):
                        addBack += word
                    # add back to the stk
                    
                    stringStk.append(addBack)
        
        
        ansStk = []
        while stringStk:
            ansStk.append ( stringStk.pop()  )
        ans = ""
        while ansStk:
            ans+= ansStk.pop()
        return ans
                    


