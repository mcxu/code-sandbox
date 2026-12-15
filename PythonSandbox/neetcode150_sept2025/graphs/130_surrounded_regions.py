# https://leetcode.com/problems/surrounded-regions/description/

class Solution:
    """ Let m = num rows, m = num cols of board
    Time complexity: nested for loops in solve() -> O(m*n)
    If board is 1 big region, then cover() -> O(m*n)
    Total: O(m*n)

    Space complexity: board -> O(m*n)
    seen -> max O(m*n) tuples
    region -> max O(m*n) tuples
    Total: O(m*n)
    """
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        seen = set()
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == "O" and (r, c) not in seen:
                    region = []
                    is_root = True
                    self.cover(board, r, c, seen, region, is_root)

    # Return True when this O region touches the border.
    def cover(self, board, r, c, seen, region, is_root) -> bool:
        if not 0 <= r < len(board) or not 0 <= c < len(board[0]):
            return False

        if board[r][c] == "X" or (r, c) in seen:
            return False

        seen.add((r, c))
        region.append((r, c))
        board[r][c] = "X"

        on_edge = r in (0, len(board)-1) or c in (0, len(board[0])-1)
        on_edge |= self.cover(board, r-1, c, seen, region, False)
        on_edge |= self.cover(board, r+1, c, seen, region, False)
        on_edge |= self.cover(board, r, c-1, seen, region, False)
        on_edge |= self.cover(board, r, c+1, seen, region, False)

        # A child call can finish before the border is found. Only the first
        # call has the full region, so it restores every cell after the search.
        if is_root and on_edge:
            for rr, cc in region:
                board[rr][cc] = "O"
        return on_edge
        
    def test1(self):
        board = [
            ["X", "X", "X", "X"], 
            ["X", "O", "O", "X"], 
            ["X", "X", "O", "X"], 
            ["X", "O", "X", "X"]]
        self.solve(board)
        print("board:\n")
        for r in board:
            print(r)

    def test2(self):
        board = [["X"]]
        self.solve(board)
        print("board:\n")
        for r in board:
            print(r)
        expected = [["X"]]
        assert board == expected
    
    def test3(self):
        board = [
            ["O","O","O"],
            ["O","O","O"],
            ["O","O","O"]]
        self.solve(board)
        print("board:\n")
        for r in board:
            print(r)
        expected = [
            ["O","O","O"],
            ["O","O","O"],
            ["O","O","O"]]
        assert board == expected
    
    def test4(self):
        board = [
            ["O","O","O","O","X","X"],
            ["O","O","O","O","O","O"],
            ["O","X","O","X","O","O"],
            ["O","X","O","O","X","O"],
            ["O","X","O","X","O","O"],
            ["O","X","O","O","O","O"]]
        print("board:\n")
        self.solve(board)
        for r in board:
            print(r)
        expected = [
            ["O","O","O","O","X","X"],
            ["O","O","O","O","O","O"],
            ["O","X","O","X","O","O"],
            ["O","X","O","O","X","O"],
            ["O","X","O","X","O","O"],
            ["O","X","O","O","O","O"]]
        assert board == expected 

if __name__ == "__main__":
    s = Solution()
    # s.test1()
    # s.test2()
    # s.test3()
    s.test4()
