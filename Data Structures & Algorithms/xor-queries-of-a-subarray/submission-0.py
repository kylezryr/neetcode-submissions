class Solution:
    def xorQueries(self, arr: List[int], queries: List[List[int]]) -> List[int]:
        n = len(arr)
        prefixXors = [0] * n
        prefixXors[0] = arr[0]

        for i in range (1, n):
            prefixXors[i] = prefixXors[i-1] ^ arr[i]

        output = []
        for start, end in queries:
            if start == end:
                output.append(arr[start])
                continue
            if start > 0:
                output.append(prefixXors[start - 1] ^ prefixXors[end])
            else:
                output.append(prefixXors[end])
        
        return output
