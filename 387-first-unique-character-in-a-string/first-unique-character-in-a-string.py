class Solution(object):
    def firstUniqChar(self, s):
        frequncy = {}
        for char in s:
            if char in frequncy:
                frequncy[char] +=1
            else:
                frequncy[char] = 1
            
        for index, char in enumerate(s):
            if frequncy[char] == 1:
                return index
            
        return -1
