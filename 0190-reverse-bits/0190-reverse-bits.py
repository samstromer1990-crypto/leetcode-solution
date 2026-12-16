class Solution:
    def reverseBits(self, n: int) -> int:
        def to_32bit_binary(n):
            return format(n & 0xFFFFFFFF, '032b')
        
        t = to_32bit_binary(n)
        s = t[::-1]
        return int(s, 2)
        