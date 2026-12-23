class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        history = {}
        
        for i, num in enumerate(nums):
            comp = target - num
            if comp in history:
                return [history[comp], i]
            else:
                history[num] = i
        