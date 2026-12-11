class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set(nums)
        numsL = len(nums)

        maxG = 0
        for i in range(numsL):
            if nums[i] - 1 in hs:
                continue
            maxL = 1
            j = nums[i]
            while j + 1 in hs:
                maxL += 1
                j += 1
            if maxL > maxG:
                maxG = maxL
        return maxG