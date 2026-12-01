class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ht = {}
        for i, stri in enumerate(strs):
            chars = [0 for x in range(26)]
            for j in stri:
                chars[ord(j) - 97] += 1
            key = tuple(chars)
            if ht.get(key) is None:
                ht[key] = [stri]
            else:
                ht[key].append(stri)
        out = []
        for key, value in ht.items():
            out.append(value)
        return out