class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ht = {}
        for num in nums:
            ht[num] = 1 + ht.get(num, 0)
        
        flist = [[] for i in range(len(nums) + 1)]

        for key, value in ht.items():
            flist[value].append(key)

        out = []
        for i in range(len(flist) - 1, 0, -1):
            for j in flist[i]:
                out.append(j)
                if len(out) == k:
                    return out
        return out