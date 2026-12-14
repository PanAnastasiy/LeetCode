class Solution:

    def getSeconds(self, time: str) -> int:
        parts = list(map(int, time.split(':')))

        return parts[0] * 3600 + parts[1] * 60 + parts[2]

    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        return self.getSeconds(endTime) - self.getSeconds(startTime)
