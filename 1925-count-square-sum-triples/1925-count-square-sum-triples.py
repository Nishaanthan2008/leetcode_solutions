import math
class Solution:
    def countTriples(self, n: int) -> int:
        ans =  []
        for a in range(1,n+1):
            for b in range(1,n+1):
                d = a*a + b*b
                c= math.isqrt(d)
                if c <= n and c*c==d:
                    ans.append((a,b,c))
        return len(ans)
            
        