import heapq

class MedianFinder:

    def __init__(self):
        self.maxHeap = []
        self.minHeap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.minHeap, num)
        minPopped = heapq.heappop(self.minHeap)
        heapq.heappush_max(self.maxHeap, minPopped)
        
        if len(self.minHeap) < len(self.maxHeap):
            maxPopped = heapq.heappop_max(self.maxHeap)
            heapq.heappush(self.minHeap, maxPopped)

    def findMedian(self) -> float:
        if not self.minHeap:
            return 0
        med = self.minHeap[0]
        if len(self.minHeap) == len(self.maxHeap):
            med = (self.maxHeap[0] + self.minHeap[0])/2
        return med
            

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()