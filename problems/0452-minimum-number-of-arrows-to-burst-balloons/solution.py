class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x:x[1])
        arrow=0
        last=-10000000000
        for i in points:
            if i[0]>last:
                arrow+=1
                last= i[1]
        return arrow
