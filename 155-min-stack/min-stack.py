class MinStack:

    def __init__(self):
        self.minStk = []
        self.stk = []

    def push(self, value: int) -> None:
        self.stk.append(value)
        # we want to add to min stk if its smaller then prev add new else add cur
        if not self.minStk:
            self.minStk.append(value)

        elif self.minStk and self.minStk[-1] > value:
            self.minStk.append(value)
        
        else:
            self.minStk.append(self.minStk[-1])
        
        
    def pop(self) -> None:
        self.minStk.pop()
        self.stk.pop()
        

    def top(self) -> int:
        return self.stk[-1]
        

    def getMin(self) -> int:
        return self.minStk[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()