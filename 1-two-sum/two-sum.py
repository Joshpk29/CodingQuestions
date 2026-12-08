class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for item_0 in range(len(nums)):
            for item_1 in range((item_0+1),len(nums)):
                if nums[item_0]+nums[item_1] == target:
                    return [item_0, item_1]
