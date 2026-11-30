class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ht = {}
        for i, num in enumerate(nums):
            x = ht.get(nums[i])
            if x is not None:
                return [x, i]
            ht[target-nums[i]] = i