class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time = 0
        maxHeap = []
        freq = {}
        queue = deque()

        for task in tasks:
            freq[task] = freq.get(task, 0) + 1
        
        for task, count in freq.items():
            heapq.heappush(maxHeap, -count)

        while maxHeap or queue:
            time += 1
            if maxHeap:
                # add 1 because all the values are negative already
                newCount = heapq.heappop(maxHeap) + 1
                newEnd = time + n
                if newCount != 0:
                    queue.append((newCount, newEnd))
            
            #that means that we've gone thru inital tasks and havent reached the next point where a task is available after cooldown interval, so we can just skip to that time to save iterations we do this before time += 1 since time += 1 is the default pace for checking tasks and after checking the maxheap for available tasks
            else:
                time = queue[0][1]

            if queue and queue[0][1] <= time:
                task = queue.popleft()
                count = task[0]
                heapq.heappush(maxHeap, count)
            

        return time