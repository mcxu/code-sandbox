class Solution:
    def rob_recursive(self, nums: list[int]) -> int:
        memo = {}
        maxProfit = self.helper(nums, 0, memo)
        return maxProfit

    def helper(self, nums, i, memo):
        if i < 0 or i > len(nums)-1:
            return 0

        if i in memo:
            return memo[i]

        maxProfit = max(
            self.helper(nums, i+1, memo), 
            nums[i] + self.helper(nums, i+2, memo))

        memo[i] = maxProfit
        return maxProfit

    # ===================================================

    def rob_dp(self, nums: list[int]) -> int:
        if not nums:
            return 0
        if len(nums) < 2:
            return nums[0]
        
        profits = [0] * len(nums)
        profits[0] = nums[0]
        profits[1] = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            profits[i] = max(profits[i-1], profits[i-2] + nums[i])
        #print("profits final: ", profits)
        return profits[-1]

    def rob_dp_opt(self, nums: list[int]) -> int:
        if not nums:
            return 0
        if len(nums) < 2:
            return nums[0]

        prev2, prev1 = nums[0], max(nums[0], nums[1])
        for i in range(2, len(nums)):
            prev2, prev1 = prev1, max(prev1, prev2 + nums[i])

        return prev1

    def test1(self):
        nums = [1, 2, 3, 1]
        expected = 4
        result = self.rob_dp_opt(nums)
        print(f"{result=}")
        assert expected==result

    def test2(self):
        nums = [2, 7, 9, 3, 1]
        expected = 12
        result = self.rob_dp_opt(nums)
        print(f"{result=}")
        assert expected==result

    def test3(self):
        nums = [2,1,1,2]
        expected = 4
        result = self.rob_dp_opt(nums)
        print(f"{result=}")
        assert expected==result


if __name__ == "__main__":
    s = Solution()
    # s.test1()
    # s.test2()
    s.test3()