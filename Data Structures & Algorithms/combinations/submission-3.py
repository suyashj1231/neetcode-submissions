class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        subSet = []
        currSet = []
        index = 1
        def backtrack(index):
            if len(currSet) == k:
                subSet.append(currSet.copy())
                return

            index += 1
            if index > n:
                return
            currSet.append(index)
            backtrack(index)
            currSet.pop()
            backtrack(index)
        
        backtrack(0)
        return subSet


            
