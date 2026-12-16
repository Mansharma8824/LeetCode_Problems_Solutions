class Solution(object):
    def moveZeroes(self, nums):
        first = 0
        for last in range(0,len(nums)):
            if nums[last] != 0:
                nums[first] = nums[last]
                first+=1

        while first < (len(nums)):
            nums[first] = 0
            first +=1
            
        return nums
        