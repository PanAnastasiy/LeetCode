class Solution:
    def numberOfBeams(self, bank: list[str]) -> int:
        total = 0
        counter = 0

        for i in range(len(bank)):

            ones = bank[i].count('1')

            if counter == 0 and ones > 0:
                counter = ones
            elif ones > 0:
                total += counter * ones
                counter = ones

        return total


print(Solution().numberOfBeams(["011001", "000000", "010100", "001000"]))
