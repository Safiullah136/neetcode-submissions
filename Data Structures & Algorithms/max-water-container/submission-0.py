class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left = 0
        right = len(heights) - 1
        ans = -1

        while left < right:
            mini = min(heights[left], heights[right])
            prod = (right - left) * mini
            if prod > ans:
                ans = prod

            if mini == heights[left]:
                left += 1
            else:
                right -= 1

        return ans