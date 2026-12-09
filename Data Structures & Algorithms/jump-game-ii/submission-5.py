class Solution:
    def jump(self, nums: List[int]) -> int:
        lastIndex = len(nums)-1
        minNum = 0
        indexes = {}
        indexes[lastIndex] = 0
        for i in range(len(nums)-2, -1, -1):
            if nums[i] == (lastIndex - i):
                lastIndex = i
                minNum += 1
                indexes[lastIndex] = minNum 
            elif nums[i] > (lastIndex - i):
                minNum += 1
                for j in range(lastIndex+1, min(nums[i] + i + 1, len(nums))):
                    if j in indexes:
                        minNum = min(indexes[j]+1, minNum)

                lastIndex = i
                indexes[lastIndex] = minNum            

        return minNum