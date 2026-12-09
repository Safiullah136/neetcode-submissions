class Solution:
    def __init__(self):
        self.d = {}

    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        arr = []
        f = 0
        s = 0
        for i in range(len(nums)):
            arr.append((f, s))
            if i % 2 == 0:
                f += nums[i]
            else:
                s += nums[i] 

        maximum = 0
        for i in range(len(nums)):
            print((i % 2 == 0) * 1)
            maximum = max(maximum, max(arr[i][0], arr[i][1]) +  max(f - arr[i][0] - nums[i] * (i % 2 == 0), s - arr[i][1] - nums[i] * (i % 2 == 1)))

        return maximum