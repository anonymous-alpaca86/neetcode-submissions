class Solution:
    #using XOR's special features
    def missingNumber(self, nums: List[int]) -> int:
        miss=len(nums)
        for i,val in enumerate(nums):
            miss=miss^i^val
        return miss
            