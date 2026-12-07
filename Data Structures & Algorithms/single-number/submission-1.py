class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # xor trick will cancel out pairs and leave result ^ 0 = result
        result = 0
        for num in nums: 
            result ^= num
        return result
        