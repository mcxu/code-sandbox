# https://leetcode.com/problems/course-schedule-ii/description/

from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        stack = []
        visited = set()

        adjList = self.buildAdjList(prerequisites)
        #print("adjList: ", adjList)

        for i in range(numCourses):
            if i not in visited:
                cycleExists = self.topoDFS(adjList, i, stack, visited, set())
                if cycleExists:
                    return []

        return stack

    def topoDFS(self, adjList, currNode, stack, visited, currPath) -> bool:
        if currNode in currPath:
            return True
        if currNode in visited:
            return False

        currPath.add(currNode)
        for connection in adjList[currNode]:
            cycleExists = self.topoDFS(adjList, connection, stack, visited, currPath)
            if cycleExists:
                return True

        currPath.remove(currNode)
        visited.add(currNode)
        stack.append(currNode)
        return False
        
    def buildAdjList(self, edges):
        adjList = defaultdict(list)
        for course, prereq in edges:
            adjList[course].append(prereq)
        return adjList
    
    def test1(self):
        numCourses = 2
        prerequisites = [[1, 0]]
        result = self.findOrder(numCourses, prerequisites)
        print("result: ", result)
        expected = [0,1]
        assert result == expected
    
    def test2(self):
        numCourses = 4
        prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
        result = self.findOrder(numCourses, prerequisites)
        print("result: ", result)
        expected = [[0,2,1,3], [0,1,2,3]]
        assert result in expected

    def test3(self):
        numCourses = 1
        prerequisites = []
        result = self.findOrder(numCourses, prerequisites)
        print("result: ", result)
        expected = [0]
        assert result == expected
    
    def test4(self):
        numCourses = 2
        prerequisites = [[0,1],[1,0]]
        result = self.findOrder(numCourses, prerequisites)
        print("result: ", result)
        expected = []
        assert result == expected

if __name__ == "__main__":
    s = Solution()
    # s.test1()
    # s.test2()
    # s.test3()
    s.test4()
