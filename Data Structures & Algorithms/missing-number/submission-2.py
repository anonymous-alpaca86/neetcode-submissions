class Solution:
    #This is a purely mathematical approach though
    def missingNumber(self, nums: List[int]) -> int:
        sum=0
        for num in nums:
            sum+=num
        return int(len(nums)*(len(nums)+1)/2)-sum
        
         
            