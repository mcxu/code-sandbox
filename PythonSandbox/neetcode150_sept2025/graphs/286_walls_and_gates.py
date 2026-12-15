# https://neetcode.io/problems/islands-and-treasure/question?list=neetcode150

from typing import List
INF = (2**31)-1

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == 0:
                    self.traverse(grid, y, x, 0)
        return grid

    def traverse(self, grid, y, x, stepNum):
        if not (0 <= y < len(grid)) or not (0 <= x < len(grid[0])):
            return
        if grid[y][x] == -1 or stepNum > grid[y][x]:
            return
        # A cell already reached with this same distance has been expanded.
        # The gate is the one call where stepNum equals the cell and is 0.
        if stepNum == grid[y][x] and stepNum != 0:
            return

        grid[y][x] = stepNum
        self.traverse(grid, y-1, x, stepNum+1) # up
        self.traverse(grid, y+1, x, stepNum+1) # down
        self.traverse(grid, y, x-1, stepNum+1) # left
        self.traverse(grid, y, x+1, stepNum+1) # right
        

    def test1(self):
        input_ = [
            [INF,  -1,   0,  INF],
            [INF, INF,  INF,  -1],
            [INF,  -1,  INF,  -1],
            [0,    -1,  INF, INF]]
        
        output_expected = [
            [3, -1, 0, 1],
            [2,  2, 1,-1],
            [1, -1, 2,-1],
            [0, -1, 3, 4]]
        
        output = self.islandsAndTreasure(input_)
        print("output:")
        for r in output:
            print(r)
        assert output == output_expected
    
    def test2(self):
        grid=[
            [2147483647,2147483647,2147483647],
            [2147483647,-1,2147483647],
            [0,2147483647,2147483647]]
        expected = [
            [2,3,4],
            [1,-1,3],
            [0,1,2]]
        output = self.islandsAndTreasure(grid)
        print("output:")
        for r in output:
            print(r)
        assert output == expected
        
    def test3(self):
        grid=[
            [2147483647,-1,0,2147483647],
            [2147483647,2147483647,2147483647,-1],
            [2147483647,-1,2147483647,-1],
            [0,-1,2147483647,2147483647]]
        expected = [
            [3,-1,0,1],
            [2,2,1,-1],
            [1,-1,2,-1],
            [0,-1,3,4]
        ]
        output = self.islandsAndTreasure(grid)
        for r in output:
            print(r)
        assert output == expected


if __name__ == "__main__":
    s = Solution()
    # s.test1()
    s.test2()
    