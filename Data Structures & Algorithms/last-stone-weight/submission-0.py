class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        #maxHeap and pop the top two elements then push the new result but pop regardless for clean code and avoiding explicit chekcs

        maxHeap = []
        for stone in stones:
            heapq.heappush(maxHeap, -stone)
        
        #if x == y just pop twice and no push back into maxheap
        #if x != y and x < y then y = y - x and we push that result back into maxHeap

        while len(maxHeap) > 1:
            y = abs(heapq.heappop(maxHeap))
            x = abs(heapq.heappop(maxHeap))

            if x != y:
                #we do x - y in reverse to get negative version to maintain maxHeap order
                heapq.heappush(maxHeap, x - y)
        

        return abs(maxHeap[0]) if maxHeap else 0