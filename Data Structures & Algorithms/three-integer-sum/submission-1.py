class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) > 3:
            res = set()
            nums.sort()
            for i in range(0, len(nums)):
                for j in range(i + 1, len(nums)):
                    for k in range(j + 1, len(nums)):
                        if (nums[i] + nums[j] + nums[k]) == 0:
                            print("found: ", nums[i:j+1])
                            tmp = [nums[i], nums[j], nums[k]]
                            res.add(tuple(tmp))
            return  [list(i) for i in res]

        elif len(nums) == 3:
            if sum(nums) == 0:
                return [nums]
            else:
                return []
        else:
            return []