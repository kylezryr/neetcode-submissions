class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        currSum = 0
        oddCount = 0
        evenCount = 0
        count = 0

        for num in arr:
            currSum += num

            if (currSum % 2 == 1):
                count = (count + evenCount + 1) % (10**9 + 7)
                oddCount += 1
            else:
                count = (count + oddCount) % (10**9 + 7)
                evenCount += 1

        return count

