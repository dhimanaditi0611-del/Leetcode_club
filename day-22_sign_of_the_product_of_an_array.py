class Solution:
    def arraySign(self, nums: list[int]) -> int:
        a=0
        for i in nums:
            if i==0:
                return 0
            elif i<0:
                a+=1
        if a%2==0:
            return 1
        else:
            return -1