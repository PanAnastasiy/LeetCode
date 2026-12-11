class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:
        answer = []
        answer.append('.' * n)
        for i in range(1, m):
            answer.append('#' * (n - 1) + '.')
        return answer


print(Solution().createGrid(3, 3))
