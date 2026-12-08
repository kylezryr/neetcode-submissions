class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        result = [0] * n

        for i in range(n):
            currSum = 0
            for j in range(1, abs(k) + 1):
                currSum += code[(i + (j if k > 0 else -j)) % n]
            result[i] = currSum

        return result

