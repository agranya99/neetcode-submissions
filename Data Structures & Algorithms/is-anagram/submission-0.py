class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not len(s) == len(t):
            return False
        ht = {}
        for i in s:
            if i in ht:
                ht[i] += 1
            else:
                ht[i] = 1
        for j in t:
            if j in ht:
                ht[j] -= 1
            else:
                return False
        if max(ht.values()) == 0:
            return True
        return False