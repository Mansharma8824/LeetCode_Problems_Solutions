class Solution(object):
    def intersection(self, nums1, nums2):
        num1_set = set(nums1)
        nums = []
        for num in nums2:
            if (num in num1_set):
                if num not in nums:
                    nums.append(num)
                    
        return nums
        