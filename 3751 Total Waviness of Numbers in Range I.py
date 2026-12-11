class Solution:

    def checkNumber(self, n: str) -> int:
        waveness = 0
        digits = list(map(str, list(n)))

        if len(digits) < 3:
            return waveness

        for i in range(1, len(digits) - 1):
            if digits[i - 1] < digits[i] > digits[i+1] or digits[i-1] > digits[i] < digits[i+1]:
                waveness += 1

        return waveness

    def totalWaviness(self, num1: int, num2: int) -> int:
        return sum([self.checkNumber(str(num)) for num in range(num1, num2+1)])


print(Solution().totalWaviness(num1=198, num2=202))
