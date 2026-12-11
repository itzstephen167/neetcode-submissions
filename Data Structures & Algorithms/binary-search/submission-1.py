class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1 
        while low <= high:
            mid_index = (low + high) // 2
            mid_value = nums[mid_index]

            if mid_value == target:
                return mid_index
            elif mid_value < target:
                low = mid_index + 1
            else:
                high = mid_index - 1

        return -1


        
    
        