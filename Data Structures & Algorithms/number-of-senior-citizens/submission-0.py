class Solution:
    def countSeniors(self, details: List[str]) -> int:
        result = []
        number = 0
        for age in details:
            result += [int(age[len(age) - 4:len(age) - 2])]
        for age in result:
            if age > 60:
                number += 1
        return number
        