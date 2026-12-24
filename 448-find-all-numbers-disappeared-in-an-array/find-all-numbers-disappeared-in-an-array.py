class Solution(object):
    def findDisappearedNumbers(self, nums):
        set_srr = set(nums)
        disapreared_num = []
        for i in range(1,len(nums)+1):
            if i not in set_srr:
                disapreared_num.append(i)
        
        return disapreared_num
        