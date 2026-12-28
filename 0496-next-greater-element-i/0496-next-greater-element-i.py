class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stk = []
        freq ={}
        for i in nums2:
            while stk and i > stk[-1]:
                x = stk.pop()
                freq[x]=i
            stk.append(i)
        ans =[]
        for i in nums1:
            ans.append(freq.get(i,-1))
        return ans 
        