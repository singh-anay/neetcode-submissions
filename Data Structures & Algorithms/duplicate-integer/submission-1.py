class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        poop = set()
        for num in nums:
            if num in poop:
                return True 
            poop.add(num)
        return False
    
        