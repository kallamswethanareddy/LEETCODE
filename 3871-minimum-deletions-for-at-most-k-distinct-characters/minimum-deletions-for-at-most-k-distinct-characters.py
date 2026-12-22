class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        a=''
        for i in s:
            if i not in a:
                a+=i
        if len(a)<=k:
            return 0
        b=[]
        for i in a:
            b.append(s.count(i))
        b.sort()
        return sum(b[:len(a)-k])