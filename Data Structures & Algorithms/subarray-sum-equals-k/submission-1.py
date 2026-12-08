class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefixSums = {0: 1}
        count = 0
        currSum = 0

        for num in nums:
            currSum += num
            diff = currSum - k
            count += prefixSums.get(diff, 0)
            prefixSums[currSum] = prefixSums.get(currSum, 0) + 1

        return count