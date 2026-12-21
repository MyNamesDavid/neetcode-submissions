class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_string = self.cleanString(s)

        left, right = 0, len(clean_string) - 1
        while left < right:
            if clean_string[left] != clean_string[right]:
                return False
            left +=1
            right-=1
        return True

    def cleanString(self, s: str) -> str:
        result = ""

        for c in s:
            if (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9')):

                result += c.lower()

        return result