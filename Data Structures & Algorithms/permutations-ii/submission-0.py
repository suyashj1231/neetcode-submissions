from collections import Counter
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        subset = []
        currset = []
        hashmap = Counter(nums)
        def dfs():
            if len(currset) == len(nums):
                subset.append(currset.copy())
                return

            for i in hashmap: 
                if hashmap[i]>0:
                    hashmap[i] -=1
                    currset.append(i)

                    dfs()

                    hashmap[i] += 1
                    currset.pop()
        
        dfs()
        return subset



