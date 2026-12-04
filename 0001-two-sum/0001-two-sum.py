class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Dictionary to store: {value: index}
        prev_map = {}
    
        for i, n in enumerate(nums):
            diff = target - n
            # If the complement exists in the map, we found the solution
            if diff in prev_map:
                return [prev_map[diff], i]
            # Otherwise, add current number and index to the map
            prev_map[n] = i
