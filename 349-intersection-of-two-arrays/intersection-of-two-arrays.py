class Solution(object):
    def intersection(self, nums1, nums2):
        num1_set = set(nums1)
        result = set()
        for num in nums2:
            if num in num1_set:
                result.add(num)
                    
        return list(result)
        