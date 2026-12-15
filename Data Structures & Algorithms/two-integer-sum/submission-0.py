class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dif, i = {}, 0
        for n in nums:
            if n in dif:
                return [dif.get(n), i]
            dif[target-n]=i
            i+=1
        return [-1,-1]