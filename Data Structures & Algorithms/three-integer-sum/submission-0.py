class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums.sort()
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            target = -nums[i]
            while left < right:
                curr_sum = nums[left] + nums[right]

                if curr_sum > target:
                    right = right - 1
                elif curr_sum < target:
                    left = left + 1
                else:
                    ans.add( (nums[left], nums[right], -target) )
                    right = right - 1



        return [list(i) for i in ans]