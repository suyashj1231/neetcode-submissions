class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        reqs = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            reqs[crs].append(pre)
        # 3 states, visited, visting, unvisited
        visited = set()
        cycles = set()
        res = []
        def dfs(crs):
            if crs in cycles: return False 
            if crs in visited:
                return True
            cycles.add(crs)
            for pre in reqs[crs]:
                if not dfs(pre):
                    return False

            cycles.remove(crs)
            visited.add(crs)
            res.append(crs)

            return True
        

        for crs in range(numCourses):
            if dfs(crs) == False: return []
        
        return res
                
        