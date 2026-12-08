class Solution:
    def countAndSay(self, n: int) -> str:
        current = "1"

        # Run n - 1 times because current already represents n = 1
        while n > 1:
            new = []
            i = 0

            while i < len(current):
                digit = current[i]
                count = 0

                while i < len(current) and current[i] == digit:
                    count += 1
                    i += 1

                new.append(str(count))
                new.append(digit)

            current = "".join(new)
            n -= 1       

        return current