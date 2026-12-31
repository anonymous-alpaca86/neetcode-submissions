class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        mask=0xFFF
        temp_sum=(a^b)&mask
        carry=((a&b)<<1)&mask
        while carry:
            saved_sum=temp_sum
            temp_sum=(saved_sum^carry)&mask
            carry=((saved_sum&carry)<<1)&mask
        if temp_sum&(1<<11):
            temp_sum-=1<<12
        return temp_sum

   
