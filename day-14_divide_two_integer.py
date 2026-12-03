class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        negative=(dividend<0)!=(divisor<0)
        a=abs(dividend)
        b=abs(divisor)
        count=0
        while a>=b:
            temp=b
            multiple=1
            while a>=temp+temp:
                temp+=temp
                multiple+=multiple
            a-=temp
            count+=multiple
        if negative:
            count=-count
        return min(max(count, -2**31), 2**31 - 1)