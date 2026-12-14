class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphabet_map = {"a": "a", "b" : "b", "c": "c", "d": "d", "e": "e", "f": "f", "g": "g", "h": "h", "i": "i", "j": "j", "k": "k", "l": "l", "m": "m", "n": "n", "o": "o", "p": "p", "q": "q", "r": "r", "s": "s", "t": "t", "u": "u", "v": "v", "w": "w", "x": "x", "y": "y", "z": "z", "A": "a", "B" : "b", "C": "c", "D": "d", "E": "e", "F": "f", "G": "g", "H": "h", "I": "i", "J": "j", "K": "k", "L": "l", "M": "m", "N": "n", "O": "o", "P": "p", "Q": "q", "R": "r", "S": "s", "T": "t", "U": "u", "V": "v", "W": "w", "X": "x", "Y": "y", "Z": "z", "0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9"}
        result = ""
        i = 0
        s = s.replace(" ", "")
        while i < len(s):
            if s[i] in alphabet_map:
                result += alphabet_map[s[i]]
            i += 1
        result_2 = ""
        for i in range(len(result)):
            result_2  += result[len(result) - i - 1]
        return result == result_2
        