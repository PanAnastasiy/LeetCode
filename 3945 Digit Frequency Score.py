from collections import Counter as c
from functools import reduce

class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        dct = c(str(n))

        return reduce(lambda x, y: x + int(y[0]) * y[1], dct.items(), 0)
