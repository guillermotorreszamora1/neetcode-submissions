from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq = defaultdict(int)
        t_freq = defaultdict(int)
        for char in s:
            s_freq[char] = s_freq[char] + 1;

        for char in t:
            t_freq[char] = t_freq[char] + 1
        

        return s_freq == t_freq