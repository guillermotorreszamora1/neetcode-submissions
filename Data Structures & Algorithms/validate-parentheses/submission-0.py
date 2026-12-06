open_chars_dict = {
    "]":"[",
    "}":"{",
    ")":"(",
}
open_chars = open_chars_dict.values()
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char in open_chars:
                stack.append(char)
            if char in open_chars_dict:
                if stack == []:
                    return False
                open = stack.pop()
                if open!=open_chars_dict[char]:
                    return False
        if stack != []:
            return False
        return True
                