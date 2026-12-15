class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        for _ in range(k):
            updated = nums.copy()
            for i in range(len(nums)):
                if i > 0 and nums[i] > nums[i-1]:
                    updated[i] += 1
                if i < len(nums)-1 and nums[i] <= nums[i+1]:
                    updated[i] -= 1
            nums = updated
            #print("updated final: ", updated)
        
        return nums

    def test1(self):
        nums = [3, 1, 2, 4, 2]
        k = 1
        output = self.simulateArray(nums, k)
        print("output: ", output)
        expected = [3,0,2,5,2]
        assert output == expected
    
    def test2(self):
        nums = [1,1,2,2]
        k = 2
        output = self.simulateArray(nums, k)
        print("output: ", output)
        expected = [-1,-1,2,2]
        assert output == expected
    

if __name__ == "__main__":
    s = Solution()
    # s.test1()
    s.test2()