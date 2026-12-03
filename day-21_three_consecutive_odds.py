class Solution:
    def threeConsecutiveOdds(self, arr: list[int]) -> bool:
        a=0
        for i in arr:
            if i%2!=0:
                a+=1
            else:
                a=0

            if a==3:
                return True

        return False