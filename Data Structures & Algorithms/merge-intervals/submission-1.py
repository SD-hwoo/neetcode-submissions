class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) < 2:
            return intervals
        # First, sort all
        intervals.sort()
        start = intervals[0][0]
        end = intervals[0][1]
        result = []

        for i in range(1, len(intervals)):
            cur_st = intervals[i][0]
            cur_ed = intervals[i][1]
            
            if start <= cur_st <= end:
                if cur_ed > end:
                    end = cur_ed
            else:
                result.append([start, end])
                start = cur_st
                end = cur_ed
        result.append([start, end])
        return result
