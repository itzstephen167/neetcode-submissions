class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)-1):
            temp = arr[i+1]
            for j in range(i+1, len(arr)):
                if arr[j] > temp:
                    temp = arr[j]
                arr[i] = temp
        arr[-1] = -1
        return arr