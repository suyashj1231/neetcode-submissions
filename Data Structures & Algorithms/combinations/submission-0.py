class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        subSet = []
        currSet = []
        index = 1
        def dfs(digits, index):
            if digits == k:
                subSet.append(currSet.copy())
                return

            index += 1
            if index > n:
                return
            currSet.append(index)
            dfs(digits+1, index)
            currSet.pop()
            dfs(digits, index)
        
        dfs(0,0)
        return subSet


            
