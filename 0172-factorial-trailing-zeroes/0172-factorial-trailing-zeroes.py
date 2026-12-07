import math


class Solution:
    def trailingZeroes(self, n: int) -> int:
        num = math.factorial(n)
        count = 0

        while num % 10 == 0:
            count += 1
            num //= 10

        return count