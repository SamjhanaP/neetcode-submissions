class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights)-1
        max_vol = 0

        while left<right:
            width = right-left

            vol = width*min(heights[left],heights[right])

            max_vol = max(vol,max_vol)
            
            if heights[left]<heights[right]:
                left +=1
            elif heights[left]>heights[right]:
                right-=1
            else:
                left+=1
                right-=1
        return max_vol


