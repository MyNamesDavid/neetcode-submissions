class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #Sets can be used to show if there are duplicates
        duplicates = set()

        for i in range(len(nums)):
            if nums[i] in duplicates:
                return True
            else:
                duplicates.add(nums[i])
        
        return False
        