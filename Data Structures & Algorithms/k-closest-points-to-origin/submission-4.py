import math;
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        #distance formula = sqrt((x1 - x2)^2 + (y1 - y2)^2)
        maxHeap = []
        res = []

        for point in points:
            x1 = point[0]
            y1 = point[1]
            dist = (x1 ** 2) + (y1 ** 2)
            heapq.heappush(maxHeap, (-dist, (x1, y1)))
            if len(maxHeap) > k:
                heapq.heappop(maxHeap)
        

        #to get k smallest either you take top k elements in a minheap and reduce k till it hits 0 or maintain a maxHeap of size k because its easy to pop largest element when maxHeap goes over size k, but you wont have smallest elements in sorted order but then you can just use the reverse function which would be O(k) but that doesnt worsen the time complexity because k <= n.
            
        for point in maxHeap:
            res.append([point[1][0], point[1][1]])
        
        res.reverse()

        return res

#Time Complexity
# - Maintaining max-heap: O(n log k)
# - Popping k elements: O(k log k)
# - Reversing result: O(k)
# - Overall time: O(n log k)
# - Space: O(k)