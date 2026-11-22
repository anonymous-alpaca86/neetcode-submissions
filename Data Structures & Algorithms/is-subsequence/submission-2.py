class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s)>len(t):
            return False
        elif len(s)==0:
            return True
        elif len(t)==0:
            return False
        s_count=0
        t_count=0
        while t_count<len(t):
            if s_count==len(s)-1:
                return True
            elif t[t_count]==s[s_count]:
                s_count+=1
            t_count+=1
        return False
            