class Solution:
    def reverse(self, x: int) -> int:
        is_negative=False
        if x<0:
            x=-x
            is_negative=True
        total=0
       
        
        while x>0:
            digit=x%10
            total=total*10+digit
            x=x//10
        if is_negative:
            total=-total
        if total>2**31-1 or total<-2**31:
            return 0
        else: 
            return total







       

