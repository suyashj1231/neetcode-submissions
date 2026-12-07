from collections import deque
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        # google.com interview me
        if "0000" in deadends:
            return -1
        def children(state):
            res = []
            for i in range(4):
                # clockwise
                digit = (int(state[i]) + 1)%10
                res.append(state[:i]+str(digit)+state[i+1:])
                # anti-clockwise
                digit = (int(state[i]) - 1 + 10)%10
                res.append(state[:i]+str(digit)+state[i+1:])
            return res

        q = deque() # state, turns
        q.append(["0000",0])
        visited = set(deadends)
        while q:
            state, turns = q.popleft()
            if state == target: return turns
            for child in children(state):
                if child not in visited:
                    visited.add(child)
                    q.append([child, turns+1])
        return -1
        