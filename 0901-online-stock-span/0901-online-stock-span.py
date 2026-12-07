class StockSpanner:

    def __init__(self):
        self.stack=[]

    def next(self, price: int) -> int:
        span=1
        s=0
        while self.stack and self.stack[-1][0]<=price:
            s+=span
            p,span=self.stack.pop()
        self.stack.append((price,span+s))
        return span+s


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)