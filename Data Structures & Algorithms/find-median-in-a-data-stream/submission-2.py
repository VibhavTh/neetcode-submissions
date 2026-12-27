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


# Complexity
# Let n be the total number of elements added to the data stream.
# Method	Time complexity
# __init__()	O(1)
# addNum()	    O(log n)
# findMedian()	O(1)

# For addNum():
# - Compare number with heap root: O(1)
# - Push into appropriate heap: O(log n)
# - Check heap sizes: O(1)
# - Pop and push during rebalancing: O(log n)
# Since at most one rebalancing is required per insertion, this simplifies to O(log n).

# For findMedian():
# - Compare heap sizes: O(1)
# - Access heap roots: O(1)
# - Calculate median: O(1)
# Overall: O(1).

# Space complexity: O(n), since both heaps collectively store all n elements. Each method requires O(1) additional working space.

# Total time for n insertions: O(n log n).

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()