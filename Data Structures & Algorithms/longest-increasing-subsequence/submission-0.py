class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        L = []
        for i in range(len(nums)):
            # min LIS is the number itself
            L.append(1)
            # check if we can append to another subsequence
            for j in range(i):
                # num needs larger then previous num 
                # and must increase the current longest subsequence
                if nums[j] < nums[i] and L[i] < (1 + L[j]):
                    L[i] = 1 + L[j]
        return max(L)

        