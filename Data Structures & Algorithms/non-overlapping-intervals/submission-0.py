class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        #not in sorted order so a solution would be to sort it first
        #we can have duplicates so need to possibly add to a set first
        # touching endpoints are not overlapping so only if s2 < e1
        #we take the length of the orignal interval - the length of the merged interval to see how many combined intervals the merged interval has 


        #brute force would be to go through each combination but that would be O(2^n)

        #so we need to first sort the intervals to check for overlapping intervals properly

        #then we need to check if adjacent intervals are overlapping with a greedy algorithm since we need minimum removals we check if two adjacent intervals are overlapping then take the minimum end since that minimizes the chances of overlapping with the next interval and would always be the best option
        
        #if adjacent intervals are not overlapping then we move prevEnd to next interval to compare with future intervals



        # [1,2], [1,3], [2,3], [3,4]

        intervals.sort(key=lambda i: i[0])
        prevEnd = intervals[0][1]
        res = 0

        for i in range(1, len(intervals)):
            #check if overlapping with previous interval end then we know that we only need to keep one of them and we keep the one with the smaller end to compare with future intervals. We remove one of them for sure so we add 1 to res
            if intervals[i][0] < prevEnd:
                res += 1
                prevEnd = min(prevEnd, intervals[i][1])
            
            else:
                prevEnd = intervals[i][1]
            

        return res

        
        