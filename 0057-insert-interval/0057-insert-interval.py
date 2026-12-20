class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        ans = []
        result = []

        #step 1 add
        for i in range(len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]
            ans.append([start , end])

        start = newInterval[0]
        end = newInterval[1]

        ans.append([start , end])
        #step2 sort
        ans.sort()

        #step3 merge
        start1 = ans[0][0]
        end1 = ans[0][1]

        for i in range(1 , len(ans)):
            start2 = ans[i][0]
            end2 = ans[i][1]

            if end1 >= start2:
                end1 = max(end1 , end2)
                
            else:
                result.append([start1 , end1])
                start1 = start2
                end1 = end2
        result.append([start1 , end1])
        return result
        

