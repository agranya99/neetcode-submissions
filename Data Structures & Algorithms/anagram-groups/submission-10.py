class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ht = {}
        for i, stri in enumerate(strs):
            chars = [0] * 26
            for tmp, j in enumerate(stri):
                chars[ord(j) - 97] += 1
            key = tuple(chars)
            if ht.get(key) is None:
                ht[key] = [stri]
            else:
                ht[key].append(stri)
        return list(ht.values())