class Solution:
    def isHappy(self, n: int) -> bool:
        S = 0
        ans = False
        seen = set()

        while n >= 1:
            if n in seen:
                break
            seen.add(n)

            while n > 0:
                g = n % 10
                n = n // 10
                S = S + g * g

            n = S
            S = 0
            g = 0
            if n == 1:
                ans = True
                break

        return ans