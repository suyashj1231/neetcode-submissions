class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i = len(a) - 1
        j = len(b) - 1
        res = ""
        carry = 0

        while i >= 0 and j >= 0:
            total = int(a[i]) + int(b[j]) + carry
            carry = total // 2
            digit = total % 2
            res += str(digit)
            i-=1
            j-=1
        
        while i >= 0:
            total = int(a[i]) + carry
            carry = total // 2
            digit = total % 2
            res += str(digit)
            i-=1

        
        while j >= 0:
            total = int(a[i]) + carry
            carry = total // 2
            digit = total % 2
            res += str(digit)
            j-=1

        if carry == 1:
            res += "1"
    
        return res[::-1]

        
