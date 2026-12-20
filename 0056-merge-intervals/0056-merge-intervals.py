class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()

        if not intervals:
            return []

        ans = []

        start1 = intervals[0][0]
        end1 = intervals[0][1]

        for i in range(1, len(intervals)):
            start2 = intervals[i][0]
            end2 = intervals[i][1]

            if end1 >= start2:
                end1 = max(end1, end2)

            else:
                ans.append([start1, end1])
                start1 = start2
                end1 = end2

        ans.append([start1, end1])

        return ans
