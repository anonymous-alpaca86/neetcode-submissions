class Solution:
    def countBits(self, n: int) -> List[int]:
        my_lst=[]
        for i in range(n+1):
            my_lst.append(self.count1(i))
        return my_lst

    def count1(self, n):
        count=0
        while n:
            n=n&(n-1)
            count+=1
        return count