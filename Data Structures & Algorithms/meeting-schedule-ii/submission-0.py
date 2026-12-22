"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        print(start, end)
        # [[0,30],[5,10],[15,20]]
        # Start: [0, 5, 15] 
        # End: [30, 10, 20]

        res, count = 0, 0

        #pointers for start and end arrays
        s, e = 0, 0

        while s < len(intervals):
            if start[s] < end[e]:
                count += 1
                s += 1
                res = max(res, count)
            
            else:
                count -= 1
                e += 1
            
            #res = max(res, count)

        return res