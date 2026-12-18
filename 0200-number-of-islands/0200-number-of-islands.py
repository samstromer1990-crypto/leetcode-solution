class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def check_right(i: int, j: int) -> bool:
            return j + 1 < cols and grid[i][j + 1] == "1"

        def check_down(i: int, j: int) -> bool:
            return i + 1 < rows and grid[i + 1][j] == "1"

        def sink(i: int, j: int) -> None:
            stack = [(i, j)]
            grid[i][j] = "0"
            while stack:
                r, c = stack.pop()
                if check_right(r, c):
                    grid[r][c + 1] = "0"
                    stack.append((r, c + 1))
                if check_down(r, c):
                    grid[r + 1][c] = "0"
                    stack.append((r + 1, c))
                if c - 1 >= 0 and grid[r][c - 1] == "1":
                    grid[r][c - 1] = "0"
                    stack.append((r, c - 1))
                if r - 1 >= 0 and grid[r - 1][c] == "1":
                    grid[r - 1][c] = "0"
                    stack.append((r - 1, c))

        island = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1":
                    island += 1
                    sink(i, j)
        return island