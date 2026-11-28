class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = defaultdict(list)

        for string in strs:
            key = "".join(sorted(string))
            anagram_groups[key].append(string)

        result = []
        for key in anagram_groups:
            result.append(anagram_groups[key])

        return result