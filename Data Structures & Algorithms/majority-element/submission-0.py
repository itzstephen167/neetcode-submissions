class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        result = {}
        n = len(nums)
        for num in nums:
            if num in result:
                result[num] += 1
            else:
                result[num] = 1
        for num in result:
            if result[num] > n // 2:
                return num
        