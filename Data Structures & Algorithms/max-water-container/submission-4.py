class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # two pointer approach: pointers converge
        l, r = 0, len(heights) - 1
        max_amount = 0 # initialize max_amount

        while l < r:
            smaller_height = min(heights[l], heights[r]) # calculate current height
            current_amount = smaller_height * (r - l)
            max_amount = max(max_amount, current_amount) # update max amount if valid

            # update pointer logic: move the smaller pointer in to get taller candidate
            if heights[l] <= heights[r]: # equals scenario does not matter as long as one side moves 
                l += 1
            else:
                r -= 1

        return max_amount