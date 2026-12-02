class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ht = {}
        for num in nums:
            ht[num] = 1 + ht.get(num, 0)
        sht = {k: v for k, v in sorted(ht.items(), key=lambda item: item[1], reverse=True)}
        slist = list(sht)
        out = []
        for i in range(k):
            out.append(slist[i])
        return out