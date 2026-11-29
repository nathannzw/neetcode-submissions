class TimeMap:

    def __init__(self):
        self.key_store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.key_store:
            return ""

        res_list = self.key_store[key]
        res = ""
        l, r = 0, len(res_list) - 1
        while l <= r:
            m = (l + r) // 2
            if res_list[m][1] <= timestamp: 
                res = res_list[m][0] # save valid result, but search for even more recent timestamp
                l = m + 1 # close down to right search space for more recent timestamp
            else: # not valid result in this right space
                r = m - 1 # close down to left search space
        return res