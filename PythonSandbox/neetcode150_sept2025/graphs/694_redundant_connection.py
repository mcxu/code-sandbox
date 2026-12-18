# https://leetcode.com/problems/redundant-connection/description/
from collections import defaultdict

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        adjList = self.buildAdjList(edges)
        #print("adjList initial: ", adjList) 
        
        validEdges = []
        
        for node in range(1, len(edges)+1):
            #print("=== node: ", node)
            # remove
            er = edges[node-1] # edge to remove
            #print('er:', er)
            adjList[er[0]].remove(er[1])
            adjList[er[1]].remove(er[0])
            #print("adjList after remove:", adjList)
            
            #  detectCycle
            visited = set()
            cycleExists = False
            for n2 in adjList:
                #print("n2: ", n2, "   visited: ", visited)
                if n2 not in visited:
                    cycleExists = self.detectCycle(adjList, n2, visited, -1)
                #print("cycleExists: ", cycleExists)
                if cycleExists:
                    break
            if not cycleExists:
                validEdges.append(er)

            # add back
            adjList[er[0]].add(er[1])
            adjList[er[1]].add(er[0])
            #print("adjList after add back: ", adjList)
        
        return validEdges[-1] if validEdges else None

    # Detect cycle for undirected adjacency list, starting from a particular node. 
    # True if cycle detected, false otherwise
    def detectCycle(self, adjList, node, visited, parent):
        visited.add(node)
        for conn in adjList[node]:
            if conn == parent:
                continue
            if conn in visited:
                return True
            cycleExists = self.detectCycle(adjList, conn, visited, node)
            if cycleExists:
                return True
        return False
    
    # build undirected adjacency list
    def buildAdjList(self, edges):
        adjList = defaultdict(set)
        #print("adjList: ", adjList)
        for e in edges:
            adjList[e[0]].add(e[1])
            adjList[e[1]].add(e[0])
        return adjList
    
    def test1(self):
        edges = [[1, 2], [1, 3], [2, 3]]
        expected = [2,3]
        #adjList = self.buildAdjList(edges)
        #print("adjList from test: ", adjList)
        result = self.findRedundantConnection(edges)
        print("result: ", result)

    def test2(self):
        edges = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
        expected = [1,4]
        result = self.findRedundantConnection(edges)
        print("result: ", result)

    def testDetectCycle1(self):
        edges = [[1, 2], [1, 3], [2, 3]]
        adjList = self.buildAdjList(edges)

        adjList[1].remove(2)
        adjList[2].remove(1)
        print("adjList after remove: ", adjList)

        node = 1
        visited = set()
        parent = -1
        output = self.detectCycle(adjList, node, visited, parent)
        print("output: ", output)

    def testDetectCycle2(self):
        edges = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
        adjList = self.buildAdjList(edges)

        adjList[1].remove(5)
        adjList[5].remove(1)
        print("adjList after remove: ", adjList)

if __name__ == "__main__":
    s = Solution()
    # s.testDetectCycle()
    # s.testDetectCycle2()
    s.test1()
    # s.test2()
