class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(0, len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if i == j:
        #             continue
                
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        hash_set = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hash_set:
                return [hash_set[diff], i]
            hash_set[n] = i