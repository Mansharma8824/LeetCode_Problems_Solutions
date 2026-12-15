class Solution(object):
    def reverseVowels(self, s):
        vowels = "aeiou"
        list_string = list(s)
        first = 0
        last = len(list_string)-1
        while first < last:
            if list_string[first].lower() not in vowels:
                first +=1
            elif list_string[last].lower() not in vowels:
                last -= 1
            else:
                list_string[first], list_string[last] = (
                    list_string[last], list_string[first]
                )
                first +=1
                last -= 1
                
        return "".join(list_string)
        