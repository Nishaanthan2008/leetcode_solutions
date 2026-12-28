class Solution:
    def alternateDigitSum(self, n: int) -> int:
        s=[]
        for i in str(n):
            s.append(int(i))
        for i in range(1,len(s),2):
            s[i] = -s[i]
        return sum(s)
        

        