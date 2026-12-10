class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) > 3:
            for i in range(0, len(nums)):
                for j in range(1, len(nums)):
                    for k in range(2, len(nums)):
                        pass
        elif len(nums) == 3:
            if sum(nums) == 0:
                return [nums]
            else:
                return []
        else:
            return []