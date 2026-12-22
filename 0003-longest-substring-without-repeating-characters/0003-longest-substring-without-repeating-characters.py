class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hset = set()
        left = 0
        max_len = 0
        for i in range(len(s)):
            while s[i] in hset:
                hset.remove(s[left])
                left += 1
            hset.add(s[i])
            max_len = max(max_len , i - left + 1)
        return max_len


        
        