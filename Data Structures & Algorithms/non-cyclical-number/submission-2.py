class Solution:
    def apply(self, n: int):
        result = 0
        for char in str(n):
            result += int(char)*int(char)
        return result
    def isHappy(self, n: int) -> bool:
        already_seen = set()
        while True:
            if n==1:
                return True
            if n in already_seen:
                return False
            already_seen.add(n)
            n=self.apply(n)