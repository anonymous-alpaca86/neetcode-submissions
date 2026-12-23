class Solution:
    def getSum(self, a: int, b: int) -> int:
        a=a&0xFFFF
        b=b&0xFFFF
        sol=a^b
        carry=a&b
        while carry:
            carry=carry<<1
            mid=sol
            sol=sol^carry
            carry=mid&carry

            carry=carry&0xFFFF
            sol=sol&0xFFFF

            print("sol: "+str(bin(sol)[2:])+", carry: "+str(bin(carry)[2:]))
        
        if sol & (1 << 15):
            sol -= 1 << 16
        return sol

            

            
            

