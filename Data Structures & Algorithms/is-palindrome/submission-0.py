class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = "".join([char.lower() for char in s if char.isalnum()])
        for i in range(0, len(clean_s)//2):
            if clean_s[i]!=clean_s[-i-1]:
                print(i)
                return False

        return True