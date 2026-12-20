class Solution(object):
    def thirdMax(self, nums):
        sored_arr = sorted(list(set(nums)))
        if len(sored_arr) < 3:
            return sored_arr[-1]
        return (sored_arr[-3])
        