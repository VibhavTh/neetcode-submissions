class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.minHeap = []
        self.k = k
        self.nums = nums
        for num in self.nums:
            heapq.heappush(self.minHeap, num)
            if len(self.minHeap) > self.k:
                heapq.heappop(self.minHeap)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        
        return self.minHeap[0]

        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)


# 2 4 5 8 

# 4 5 8
