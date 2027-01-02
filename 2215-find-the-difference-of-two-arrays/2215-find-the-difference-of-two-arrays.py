class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        s1 ,s2=set(nums1), set(nums2)
        ans1=[]
        for i in s1:
            if i not in s2:
                ans1.append(i)
        ans2=[]
        for j in s2:
            if j not in s1:
                ans2.append(j)
        return [ans1,ans2]
