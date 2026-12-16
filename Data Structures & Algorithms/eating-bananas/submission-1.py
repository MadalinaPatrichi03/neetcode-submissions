class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        k = max(piles)

        while l<=r:
            m = (l+r)//2
            totalHours = 0
            for b in piles:
                totalHours += math.ceil(b/m)
            if totalHours > h:
                l = m+1
            else:
                r = m-1
                k = min(k, m)
        return k