class Solution:
    def reverseBits(self, n: int) -> int:
        revered = ""

        for _ in range(32):
            if n & 1 == 1:
                revered += "1"
            else:
                revered += "0"
            
            n = n >> 1
        return int(revered, 2)