class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights)-1
        max_water = 0

        while left<right:
            width = right-left
            vol = min(heights[left],heights[right])*width 

            max_water = max(vol,max_water)

            if heights[left]<heights[right]:
                left+=1
            elif heights[left]>heights[right]:
                right -= 1
            else:
                left+=1
                right-=1
        return max_water

