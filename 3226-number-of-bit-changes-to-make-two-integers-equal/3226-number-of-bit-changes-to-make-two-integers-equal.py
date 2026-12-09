class Solution:
    def minChanges(self, n: int, k: int) -> int:
        m=bin(n)[2:]
        l=bin(k)[2:]
        maxx=max(len(l),len(m))
        m=m.zfill(maxx)
        l=l.zfill(maxx)
        c=0
        for i in range(len(l)):
            if m[i]=="0" and l[i]=="1":
                return -1
            elif m[i]=="1" and l[i]=="0":
                c+=1
        return c
