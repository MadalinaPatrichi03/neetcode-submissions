class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c)-ord('a')]+=1
            if res.get(tuple(count)):
                res[tuple(count)].append(s)
            else:
                res[tuple(count)]= [s]
        res1 =[]
        for val in res.values():
            res1.append(val)
        return res1