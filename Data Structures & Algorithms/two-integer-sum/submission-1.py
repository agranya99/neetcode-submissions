class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ht = {}
        for i in range(0, len(nums)):
            x = ht.get(nums[i])
            if not x == None:
                return [ht.get(nums[i]), i]
            ht[target-nums[i]] = i