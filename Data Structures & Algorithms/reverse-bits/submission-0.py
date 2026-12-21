class Solution:
    def reverseBits(self, n: int) -> int:
        num=0
        for i in range(32):
            num+=2**(32-i-1)*(n&1)
            n=n>>1
        return num
