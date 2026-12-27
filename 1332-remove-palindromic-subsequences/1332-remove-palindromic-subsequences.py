class Solution:
    def removePalindromeSub(self, s: str) -> int:
        def check_palindrome(t):
            i = 0
            j = len(t) - 1

            while i < j:
                if t[i] != t[j]:
                    return False
                i += 1
                j -= 1
            return True

        return 1 if check_palindrome(s) else 2