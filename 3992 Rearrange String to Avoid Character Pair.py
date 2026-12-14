class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        symbols = ''.join(list(filter(lambda a: a not in (x, y), s)))
        x_count = s.count(x)
        y_count = s.count(y)
        return y_count * y + symbols + x_count * x
