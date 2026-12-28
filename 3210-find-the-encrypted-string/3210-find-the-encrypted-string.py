class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        n = len(s)
        arr = list(s)
        ans = [""]*n
        for i in range(n):
            ans[i] = arr[(i+k)%n]
        return "".join(ans)


        