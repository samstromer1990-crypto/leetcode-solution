class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        binary1 = f"{left:032b}"
        binary2 = f"{right:032b}"

        def common(b1: str, b2: str) -> str:
            prefix = []
            for c1, c2 in zip(b1, b2):
                if c1 == c2:
                    prefix.append(c1)
                else:
                    break
            return "".join(prefix).ljust(32, "0")

        if left == right:
            return left

        val = left & -left
        idx = val.bit_length() - 1 if val else 0

        output = ""
        i = 0
        while i < len(binary1):
            bit_from_right = binary1[-(i + 1)] if i > 0 else binary1[-1]
            if bit_from_right == "1" and binary1[31 - idx] == "1":
                if right - left > 1:
                    i += 1
                    continue
                if right - left == 1:
                    output = common(binary1, binary2)
                    break
            i += 1

        if not output:
            output = common(binary1, binary2)

        return int(output, 2)