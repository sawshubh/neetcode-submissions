class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # print(set(sorted(nums)))
        num_sorted = list(set(sorted(nums)))
        cons_seq_list = []
        is_consq = 0
        for i in range(0, len(num_sorted)):
            for j in range(1, len(num_sorted)):
                diff = abs(num_sorted[i] - num_sorted[j])
                print(diff)
                # if diff > 1:
                #     is_consq = 1
                #     continue

            # is_consq += 1
            # print(is_consq)
