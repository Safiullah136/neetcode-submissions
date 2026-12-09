class Solution:
    def canJump(self, nums: List[int]) -> bool:
        lastIndex = len(nums)-1
        for i in range(len(nums)-2, -1, -1):
            if nums[i] >= (lastIndex - i):
                lastIndex = i

        return lastIndex == 0