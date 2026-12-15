class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        bucket=[[] for i in range(len(nums) + 1)]
        res = []
        for n in nums:
            freq[n]= 1+ freq.get(n,0)
        for i,j in freq.items():
            bucket[j].append(i)
        for i in range(len(bucket)-1, 0, -1):
            for j in bucket[i]:
                res.append(j)
                if len(res)==k:
                    return res
        