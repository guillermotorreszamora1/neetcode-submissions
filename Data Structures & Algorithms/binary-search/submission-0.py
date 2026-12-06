class Solution:
    def search(self, nums: List[int], target: int) -> int:
        min_index = 0
        max_index = len(nums)-1
        pivot = 0
        while min_index <= max_index:
            pivot = (max_index+min_index)//2
            if nums[pivot]==target:
                return pivot
            elif nums[pivot]>target:
                max_index=pivot-1
            elif nums[pivot]<target:
                min_index=pivot+1
        return -1