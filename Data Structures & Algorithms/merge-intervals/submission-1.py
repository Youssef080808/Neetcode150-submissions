class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i: i[0])
        nonOverlap = [intervals[0]]

        for start, end in intervals[1:]:
            lastEnd = nonOverlap[-1][1]
            
            if start <= lastEnd:
                nonOverlap[-1][1] = max(lastEnd, end)
            else:
                nonOverlap.append([start, end])
        return nonOverlap