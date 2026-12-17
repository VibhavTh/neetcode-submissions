class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    #two steps: iterate till you find insertion point where newInterval start time is less than current interval end time. Then instead of trying to insert and adjust at same time use seperaton of concerns. We add the interval to intervals then it becomes a merge interval problem and a second pass with auxiliary array makes the problem easier then trying to do it all at once.
        # res = []

        # i = 0
        

        # #edge case
        # if not intervals:
        #     return [newInterval]

        # #find insertion point
        # while newInterval[0] > intervals[i][1] and i + 1 < len(intervals):
        #     i += 1
        
        # #do this to maintain sorted order property of merge intervals problem and just make it into merge intervals problem
        # if intervals[i][0] < newInterval[0]:
        #     intervals.insert(i + 1, newInterval)
        # else:
        #     intervals.insert(i, newInterval)
        
        # res.append(intervals[0])
        

        # #merge intervals problem again
        # for i in range(1, len(intervals)):
        #     if intervals[i][0] <= res[-1][1]:
        #         res[-1][1] = max(res[-1][1], intervals[i][1])
        #     else:
        #         res.append(intervals[i])

        # return res
        




        #Time complexity: O(n) to find the insertion point. O(n) to insert the newInterval. O(n) to merge intervals that are already in sorted order. Otherwise this would become O(nlogn)

        #space complexity: O(n) with auxiliary array res.


#Single pass
        res = []
        for i in range(len(intervals)):

            #case 1: newInterval is entirely after currInterval then we havent reached insertion point yet

            if intervals[i][1] < newInterval[0]:
                res.append(intervals[i])
            
            #case 2: newInterval is entirely before currInterval will also be used to clean up after merge 
            elif newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                res.extend(intervals[i:])
                return res
            
            #case 3 we need to merge intervals and this will merge multiple times properly as long as the other two cases are not true in that iteration
            else:
                newInterval[0] = min(newInterval[0], intervals[i][0])
                newInterval[1] = max(newInterval[1], intervals[i][1])
        
        
        res.append(newInterval) 
        return res



            


            
