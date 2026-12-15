class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        total = 0

        for line in grid:
            for i in range(len(line) - 1, -1, -1):
                if line[i] < 0:
                    total += 1
                else:
                    break
        return total
