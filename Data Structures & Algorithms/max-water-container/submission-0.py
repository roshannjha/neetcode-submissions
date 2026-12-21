class Solution:
    def maxArea(self, heights: List[int]) -> int:

        slow,fast = 0,len(heights)-1
        area = 0

        while slow < fast :
            new_area = (min(heights[slow],heights[fast])) * (fast-slow)

            area = max(area,new_area)

            if heights[slow] > heights[fast] :
                fast -=1
            else:
                slow+=1


        return area
