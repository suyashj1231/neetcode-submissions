class Solution:
    def hammingWeight(self, n: int) -> int:
        # num of 1s in representation 
        # 23 - 00000...10111 (32 bit int)
        cnt = 0
        while n > 0:
            if n & 1 == 1:
                cnt +=1
            n = n >> 1
        return cnt


