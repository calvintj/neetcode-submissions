class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = {}

        for i in range(len(nums)):
            pairs[nums[i]] = i

        for j in range(len(nums)):
            pair = target - nums[j]
            if pair in pairs and j != pairs[pair]:
                return [j, pairs[pair]]
        