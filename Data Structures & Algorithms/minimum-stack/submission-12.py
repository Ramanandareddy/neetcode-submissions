class MinStack:

    def __init__(self):
        self.arr=[]
        self.arrmin=[]
        

    def push(self, val: int) -> None:
        self.arr.append(val)
        if len(self.arrmin)==0:
            self.arrmin.append(val)
        elif self.arrmin and self.arrmin[-1]>val:
            self.arrmin.append(val)
        else:
            self.arrmin.append(self.arrmin[-1])
        

        

    def pop(self) -> None:
        self.arr.pop()
        self.arrmin.pop()
        

    def top(self) -> int:
        return self.arr[-1]
        

    def getMin(self) -> int:
        return self.arrmin[-1]
        
