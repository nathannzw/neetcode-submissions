class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # instead of creating 2 dict, just use 1
        # populate with s, remove with t -> remainder should be nothing
        count_dict = {}
        if len(s) != len(t):
            return False

        for char in s:
            count_dict[char] = count_dict.get(char, 0) + 1
        for char in t:
            if count_dict.get(char, 0) == 0:
                return False
            count_dict[char] -= 1

        return count_dict is not None