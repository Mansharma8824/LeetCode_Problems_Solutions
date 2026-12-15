class Solution(object):
    def missingNumber(self, nums):
        sorted_arr = sorted(nums)
        n = len(nums)
        for i in range(n+1):
            if i < n:   
                if i != sorted_arr[i]:
                    return i
            else:
                return i
            
        return -1
