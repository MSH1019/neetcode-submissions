class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        history = set()
        for i in nums:
            if i in history:
                return True
            else:
                history.add(i)
        return False