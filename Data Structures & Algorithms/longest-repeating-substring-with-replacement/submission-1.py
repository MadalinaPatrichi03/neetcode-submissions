class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLen = 0
        l = 0
        charO = {}
        res=0
        maxf = 0
        for r in range(len(s)):
            charO[s[r]] = 1+ charO.get(s[r], 0)
            maxf=max(maxf, charO[s[r]])
            while (r-l+1)-maxf > k:
                charO[s[l]] -=1
                l+=1
            res = max(res, r-l+1)
        return res
            


        