class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda i:i[0])
        minHeap = []
        res, i = {}, 0
        for query in sorted(queries):
            while i < len(intervals) and query >= intervals[i][0]:
                start, end = intervals[i][0], intervals[i][1]
                heapq.heappush(minHeap, (end - start + 1, end))
                i += 1
            
            while minHeap and query > minHeap[0][1]:
                heapq.heappop(minHeap)

            res[query] = minHeap[0][0] if minHeap else -1



        return [res[query] for query in queries]
        

        