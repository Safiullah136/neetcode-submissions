class Solution:
    def __init__(self):
        self.d = {}

    def climbStairs(self, n: int) -> int:
        if n <= 3:
            return n

        if n-2 not in self.d:
            self.d[n-2] = self.climbStairs(n-2)
        if n-1 not in self.d: 
            self.d[n-1] = self.climbStairs(n-1)

        return self.d[n-2] + self.d[n-1]

