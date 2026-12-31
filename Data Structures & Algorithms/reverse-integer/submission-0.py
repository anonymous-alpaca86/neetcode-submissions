class Solution:
    def reverse(self, x: int) -> int:
        is_negative=False
        if x<0:
            x=-x
            is_negative=True
        num_digit=1
        total=0
        while True:
            if 10**num_digit>x:
                break
            else:
                num_digit+=1
        print(num_digit)
        
        for i in range(num_digit-1,-1,-1):
            digit=x%10
            print(digit*(10**i))
            total+=digit*(10**i)
            x=x//10
        if is_negative:
            total=-total
        if total>2**31-1 or total<-2**31:
            return 0
        else: 
            return total







       

