class Solution:
    def __init__(self):
        self.memo = {}

    # recursive
    def climbStairs(self, n: int) -> int:
        if n < 0:
            return 0
        if n <= 0:
            return 1

        if n in self.memo:
            return self.memo[n]
        
        ways = self.climbStairs(n-1) + self.climbStairs(n-2)

        self.memo[n] = ways
        return self.memo[n]


    def climbStairs_dp(self, n: int) -> int:
        ways = [1] * (n+1)
        ways[1] = 1

        for i in range(2, len(ways)):
            ways[i] = ways[i-1] + ways[i-2]

        return ways[n]


    def test1(self):
        n = 2
        ways = self.climbStairs_dp(n)
        print("ways:", ways)
        expected = 2
        assert ways == expected

    def test2(self):
        n = 3
        ways = self.climbStairs_dp(n)
        print("ways:", ways)
        expected = 3
        assert ways == expected

if __name__ == "__main__":
    s = Solution()
    s.test1()
    # s.test2()
