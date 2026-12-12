class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        result = []
        strs = ""
        for i in digits:
            strs += str(i)
        digit = int(strs) + 1
        for j in str(digit):
            result += [int(j)]
        return result
        