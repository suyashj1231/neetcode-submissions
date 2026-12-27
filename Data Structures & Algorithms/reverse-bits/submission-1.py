class Solution:
    def reverseBits(self, n: int) -> int:
        revered = 0
        for i in range(32):
            if n & 1 == 1:
                revered += 2 ** (31-i)
            else:
                pass
            n = n >> 1
        return revered