class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq = {}
        for n in nums:
            if freq.get(n):
                return True
            else:
                freq[n]=True
        return False
        