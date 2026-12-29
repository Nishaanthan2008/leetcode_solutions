class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        ans = 0
        s =set()
        for i in nums:
            if i in s:
                ans^=i
            else:
                s.add(i)
        return ans



