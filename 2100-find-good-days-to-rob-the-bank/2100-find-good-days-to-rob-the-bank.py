class Solution:
    def goodDaysToRobBank(self, security: list[int], time: int) -> list[int]:
        dec=[0]
        inc=[0]
        p=security[0]
        c=0
        for x in security[1:]:
            if p>=x:
                c+=1
                dec.append(c)
            else:
                c=0
                dec.append(0)
            p=x
        p=security[-1]
        c=0
        for x in security[-2::-1]:
            if p>=x:
                c+=1
                inc.append(c)
            else:
                c=0
                inc.append(0)
            p=x
        inc[:]=inc[::-1]
        res=[]
        for i in range(time,len(security)-time):
            if inc[i]>=time and dec[i]>=time :
                res.append(i)         
        return res