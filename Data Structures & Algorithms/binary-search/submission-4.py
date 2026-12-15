class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1

        while l<=r:
            m = (l+r) // 2
            print(m)
            if target > nums[m]:
                print("Left")
                l = m+1
            elif target < nums[m]:
                print("Right")
                r = m-1
            else:
                print("Found")
                return m
        return -1
        