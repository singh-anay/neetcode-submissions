class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sorted_map = {} 
        for num in nums:
            if num not in sorted_map:
                sorted_map[num] = 1
            else:
                sorted_map[num] += 1 
        sorted_items = sorted(
            sorted_map.items(),
            key = lambda x: x[1],
            reverse = True
        )
        result = []
        for num, count in sorted_items[:k]:
            result.append(num)
        return result   #i need to return 0 to k how to do that 