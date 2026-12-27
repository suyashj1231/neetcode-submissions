class Solution:
    def hammingWeight(self, n: int) -> int:
        # 00000...1100 -> 12 = n
        # 00000...1011 -> 11 = n-1
        # 12 & 11 = 1100 & 1011 = 1000 = 8
        cnt = 0
        while n:
            n = n & (n - 1)
            cnt += 1

        return cnt
