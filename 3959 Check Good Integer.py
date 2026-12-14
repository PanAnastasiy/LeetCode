class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digits = list(map(int, str(n)))
        total = 0
        for digit in digits:
            total += digit * (digit - 1)
        return total >= 50