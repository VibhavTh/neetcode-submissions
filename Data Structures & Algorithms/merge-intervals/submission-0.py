class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        #merge intervals where two things are true:
        #   1: interval 1's end time is > interval 2's start time to make sure that interval 1 is not just completely before interval 2 
        #   2: interval 1's start time is <= interval 2's end time to make sure that interval 1 is not completely after interval 2
        # if these are both true then we have our case where they overlap and we need to merge
        
        #. we take their min start times and max end times to merge them. Start by creating a new array with merged intervals then see if we can optimize space complexity. 


        #[[1,3],[8,10], [2,6], [15,18]]

        #inital bruthe force appraoch would be to make sure we compare all pairs using nested loops and add merge pairs to array and unmerged pairs but need to do it in sorted order too

        #we need to understand if we see intervals, timeline, we can treat them like a line with a range to use greedy on

        #[[1,3],[2,6],[8,10],[15,18]] -> 1 - 18
        
        intervals.sort(key = lambda i : i[0])
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            #we can merge them by just changing the end of the last interval currently in res since we know that the start is less than the interval i we're comparing to since we sorted by start time
            if intervals[i][0] <= res[-1][1]:
                res[-1][1] = max(res[-1][1], intervals[i][1])
            else:
                res.append(intervals[i])
        
        return res

        #time complexity:
        # sorting the intervals requires O(n log n) in python
        # iterating thru the intervals is O(n)
        # Total time complexity is: O(n log n) + O(n) = O(n log n)

        #Space Complexity:
        # O(n) for the extra output array