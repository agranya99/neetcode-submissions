class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        numsL = len(nums)
        preProduct = [nums[i] for i in range(numsL)]
        postProduct = [nums[i] for i in range(numsL)]

        for i in range(1, numsL):
            preProduct[i] = preProduct[i-1] * nums[i]
        for i in range(numsL - 2, 0, -1):
            postProduct[i] = postProduct[i+1] * nums[i]

        out = []
        for i in range(numsL):
            if i == 0:
                product = postProduct[i+1]
            elif i == numsL - 1:
                product = preProduct[i-1]
            else:
                product = preProduct[i-1] * postProduct[i+1]
            out.append(product)
        
        return out