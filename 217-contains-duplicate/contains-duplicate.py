class Solution(object):
    def containsDuplicate(self, nums):
        frequency = {}
        for num in nums:
            frequency[num] = frequency.get(num,0)+1
            if frequency[num] > 1:
                return True
        return False
        