class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        #minHeap solution not optimal
        #Brute force would be just sorting. is this same time complexity as sorting though of O(nlogn)
        # minHeap = []

        # for num in nums:
        #     heapq.heappush(minHeap, num)
        
        # while len(minHeap) != k:
        #     heapq.heappop(minHeap)

        
        # return minHeap[0]


    # | Operation | Complexity |
    # |---|---|
    # | Push n elements | O(n log n) |
    # | Pop n − k elements | O((n − k) log n) |
    # | Access root | O(1) |

 
        minHeap = []

        for num in nums:
            heapq.heappush(minHeap, num)
            if len(minHeap) > k:
                heapq.heappop(minHeap)

        
        return minHeap[0]

    # | Operation | Complexity |
    # |---|---|
    # | Push n elements | O(n log k) |
    # | Pop n − k elements | O((n − k) log k) |
    # | Access root | O(1) |