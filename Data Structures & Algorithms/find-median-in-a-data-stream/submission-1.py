class MedianFinder:

    def __init__(self):
        self.minHeap = [] #upper half values
        self.maxHeap = [] #lower half values        

    def addNum(self, num: int) -> None:
        if self.minHeap and num >= self.minHeap[0]:
            heapq.heappush(self.minHeap, num)
        else:
            #need to do negative since its a maxheap
            heapq.heappush(self.maxHeap, -num)
        
        if (len(self.minHeap) - len(self.maxHeap)) > 1:
            # 1 2  3 4 5 6
            val = heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, -val)
        
        elif (len(self.maxHeap) - len(self.minHeap)) > 1:
            # 1 2 3 4  5 6
            val = heapq.heappop(self.maxHeap)
            heapq.heappush(self.minHeap, -val)
        

    def findMedian(self) -> float:
        if len(self.maxHeap) > len(self.minHeap):
            return -self.maxHeap[0]
        elif len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        else:
            middle1, middle2 = -self.maxHeap[0], self.minHeap[0]
            return (middle1 + middle2) / 2


        
        