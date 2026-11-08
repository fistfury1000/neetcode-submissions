class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()
        j = 1
        for x in range(len(nums)-1,-1,-1):
            if j == k:
                return nums[x]
            j+=1
