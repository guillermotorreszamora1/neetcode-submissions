class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        expected_total = len(nums)*(len(nums)+1)//2
        total = sum(nums)
        return expected_total-total