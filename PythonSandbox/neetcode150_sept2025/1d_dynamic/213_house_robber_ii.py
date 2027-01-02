# https://leetcode.com/problems/house-robber-ii/
class Solution:
    def __init__(self):
        #self.func = self.rob_recursive
        self.func = self.rob_dp

    def rob_recursive(self, nums: list[int]) -> int:
        rob0th = self.helper(nums, 0, True, {})
        rob1st = self.helper(nums, 1, False, {})
        return max(rob0th, rob1st)

    def helper(self, nums, i, robbed0thHouse, memo):
        if len(nums) == 1:
            return nums[0]

        if i > len(nums)-1:
            return 0

        if robbed0thHouse and i == len(nums)-1:
            return 0
        
        if i in memo:
            return memo[i]

        robCurrent = nums[i] + self.helper(nums, i+2, robbed0thHouse, memo)
        robNext = self.helper(nums, i+1, robbed0thHouse, memo)
        memo[i] = max(robCurrent, robNext)
        return memo[i]

    #==============================================

    def rob_dp(self, nums) -> int:
        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]
        
        dp1 = [0] * len(nums) # start 0th
        dp1[0] = nums[0]
        dp1[1] = dp1[0]
        
        dp2 = [0] * len(nums) # start 1st
        dp2[1] = nums[1]

        for i in range(2, len(nums)):
            dp1[i] = max(dp1[i-1], dp1[i-2] + nums[i])
            dp2[i] = max(dp2[i-1], dp2[i-2] + nums[i])
        
        dp1[-1] = 0

        print("dp1: ", dp1)
        print("dp2: ", dp2)
        return max(dp1[-2], dp2[-1])

    def test1(self):
        nums = [2, 3, 2]
        expected = 3
        result = self.func(nums)
        print(f"{result=}")
        assert expected == result
        
    def test2(self):
        nums = [1,2,3]
        expected = 3
        result = self.func(nums)
        print(f"{result=}")
        assert expected == result

    def test3(self):
        nums = [1,2,3,1]
        expected = 4
        result = self.func(nums)
        print(f"{result=}")
        assert expected == result

if __name__ == "__main__":
    s = Solution()
    s.test1()
    s.test2()
    s.test3()