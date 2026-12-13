class StockSpanner:

    def __init__(self):
        self.l=[]
        self.stk=[]
        

    def next(self, price: int) -> int:
        self.l.append(price)
        while self.stk and self.l[self.stk[-1]]<=price:
            self.stk.pop()
        if self.stk:
            ans=len(self.l)-self.stk[-1]-1
        else:
            ans=len(self.l)
        self.stk.append(len(self.l)-1)
        return ans

        




        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
