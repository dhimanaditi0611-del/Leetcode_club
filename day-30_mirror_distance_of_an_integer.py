class Solution:
    def mirrorDistance(self, n: int) -> int:
        a=n
        reverse=0
        while n>0:
            d=n%10
            reverse=reverse*10+d
            n=n//10
        return abs(a-reverse)
