class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        answer = []

        return [sum(line) for line in matrix]
