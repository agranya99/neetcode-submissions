class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        numsL = len(nums)
        out = [1 for i in range(numsL)]

        prefix = 1
        for i in range(numsL):
            out[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(numsL - 1, -1, -1):
            out[i] *= postfix
            postfix *= nums[i]

        return out