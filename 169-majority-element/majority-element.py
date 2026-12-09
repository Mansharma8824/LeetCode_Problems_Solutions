class Solution(object):
    def majorityElement(self, nums):
        frequency = {}
        for num in nums:
            frequency[num] = frequency.get(num,0) + 1
        
        for num, count in frequency.items():
            if count > len(nums)//2:
                return num
        