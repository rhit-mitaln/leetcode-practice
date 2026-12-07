class Solution:
    def mySqrt(self, x: int) -> int:
        i = 1
        if x == 0:
            return 0
        while ((i+1)*(i+1)) <= x:
            i = i + 1
        return i

        