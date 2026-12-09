class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        reqs = {i : [] for i in range(numCourses)}
        #print(reqs)
        for crs, pre in prerequisites:
            reqs[crs].append(pre)
        #print(reqs)
        visited =set()

        def dfs(crs):
            if crs in visited: return False
            if reqs[crs] == []: return True
            
            visited.add(crs)
            for pre in reqs[crs]:
                if not dfs(pre): return False
            visited.remove(crs)
            reqs[crs] = []
            return True
        
        for i in range(numCourses):
            if not dfs(i): return False
        
        return True