class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_dict = set()
        for num in nums:
            if num in num_dict:
                return True
            else:
                num_dict.add(num)
        return False