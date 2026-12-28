class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = suffix = 1
        output = []

        # populate output array with prefixes first
        for i in range(len(nums)):
            output.append(prefix)
            prefix *= nums[i] # update prefix

        # update output array in-place with suffixes
        # reverse traversal from end of array till first element
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i] # update suffix same way as prefix

        return output