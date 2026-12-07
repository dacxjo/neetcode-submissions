class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        result = True

        if len(nums) == 1:
            return result
        
        for i in range(1, len(nums)):
            first = (nums[i-1] % 2 == 0 and nums[i] % 2 != 0)
            second = (nums[i-1] % 2 != 0 and nums[i] % 2 == 0)
            if first or second:
                result = True
            else:
                result = False
                break
        
        return result
        