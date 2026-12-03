class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        reverse_arr=nums[::-1]
        return nums+reverse_arr