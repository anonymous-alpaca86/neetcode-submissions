class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n==1:
            return True
        elif int(n)-n!=0 or n==0:
            return False
        return self.isPowerOfFour(n/4)
