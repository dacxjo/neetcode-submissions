class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        k = 1
        for pointer in range(1, len(nums)):
            if nums[pointer] != nums[k - 1]:
                nums[k] = nums[pointer]
                k += 1
        return k
                    
        