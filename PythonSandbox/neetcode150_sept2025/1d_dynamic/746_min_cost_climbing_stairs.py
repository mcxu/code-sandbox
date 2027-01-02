class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        #print("cost array: ", cost)
        costSoFar = [0] * (len(cost))
        costSoFar[0] = cost[0]
        costSoFar[1] = cost[1]

        for i in range(2, len(cost)):
            #print("i=", i)
            costSoFar[i] = cost[i] + min(costSoFar[i-1], costSoFar[i-2])
            #print("costSoFar[i]: ", costSoFar[i])

        #print("costSoFar final: ", costSoFar)

        return min(costSoFar[-1], costSoFar[-2])

    def test1(self):
        cost = [10,15,20]
        expected = 15
        mc = self.minCostClimbingStairs(cost)
        print("mc: ", mc)
        assert mc == expected

    def test2(self):
        cost = [1,100,1,1,1,100,1,1,100,1]
        expected = 6
        mc = self.minCostClimbingStairs(cost)
        print("mc: ", mc)
        assert mc == expected


if __name__ == "__main__":
    s = Solution()
    s.test1()
    #s.test2()
