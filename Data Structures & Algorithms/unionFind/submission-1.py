class UnionFind:
    
    def __init__(self, n: int):
        self.par = {i:i for i in range(n)}
        self.rank = {i:0 for i in range(n)}
        self.comp = n

    def find(self, x: int) -> int:
        p = self.par[x]
        while p != self.par[p]: # p != its parent, self parent
            self.par[p] = self.par[self.par[p]] # path compress to grandparent
            p = self.par[p]
        return p

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def union(self, x: int, y: int) -> bool:
        p1, p2 = self.find(x), self.find(y)
        if p1 == p2:
            return False
        
        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = self.par[p1]
            
        elif self.rank[p1] < self.rank[p2]:
            self.par[p1] = self.par[p2]
            
        else:
            self.par[p1] = self.par[p2]
            self.rank[p2] += 1

        self.comp -=1
        return True

    def getNumComponents(self) -> int:
        return self.comp
        

        