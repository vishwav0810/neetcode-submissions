class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a=sorted(s)
        b=sorted(t)
        c={}
        d={}
        for i in a:
            if i in c:
                c[i]+=1
            else:
                c[i]=1
        for i in b:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        if c==d:
            return True
        else:
            return False



        