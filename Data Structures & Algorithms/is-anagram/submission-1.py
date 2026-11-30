class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not len(s) == len(t):
            return False
        ht = {}
        for i in s:
            ht[i] = 1 + ht.get(i, 0)
        for j in t:
            ct = ht.get(j, 0)
            if ct == 0:
                return False
            ht[j] = ct - 1
        if max(ht.values()) == 0:
            return True
        return False