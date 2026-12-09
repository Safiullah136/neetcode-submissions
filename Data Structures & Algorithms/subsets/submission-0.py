class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        def df(nums):
            if len(nums) == 1:
                return [[nums[0]]]
            
            subs = df(nums[1:])

            new_subs = [[nums[0]]]
            for s in subs:
                new_s = s + [nums[0]]
                new_subs.append(new_s)

            return subs + new_subs

        return [[]] + df(nums)
