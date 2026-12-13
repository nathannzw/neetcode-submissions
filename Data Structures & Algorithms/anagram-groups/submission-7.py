class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            count = [0] * 26 # create character count per string
            for c in s:
                count[ord(c) - ord('a')] += 1 # populate character count
            # add count as key in hash map pointing to this string, append if key exists
            res[tuple(count)].append(s) # convert count list to tuple to be hashable

        return list(res.values())