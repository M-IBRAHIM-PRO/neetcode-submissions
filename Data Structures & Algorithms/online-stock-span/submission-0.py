class StockSpanner:

    def __init__(self):
        # Stores tuples of (price, span) in strictly decreasing order of price
        self.stack = []

    def next(self, price: int) -> int:
        span = 1
        
        # Pop all previous days with a price less than or equal to today's price
        # and accumulate their spans
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
            
        self.stack.append((price, span))
        return span
