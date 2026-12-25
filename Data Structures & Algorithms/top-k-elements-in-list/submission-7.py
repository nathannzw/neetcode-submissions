class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # build frequency map
        freq_map = {}
        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1
        
        freq_list = [[] for _ in range(len(nums) + 1)]
        for num, freq in freq_map.items():
            freq_list[freq].append(num)

        res = []
        for i in range(len(nums), 0, -1):
            if len(res) == k:
                return res
            else:
                for num in freq_list[i]:
                    res.append(num)
                    if len(res) == k:
                        return res