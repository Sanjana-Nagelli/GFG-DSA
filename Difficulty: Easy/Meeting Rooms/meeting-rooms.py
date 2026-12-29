class Solution:
    def canAttend(self, arr: list[list[int]]) -> bool:
        # code here
        arr.sort(key=lambda x:x[0])

        last_end=float('-inf')

        for start, end in arr:
            if start>=last_end:
                last_end=end
            else:
                return False

        return True