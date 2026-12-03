class Solution:
    def countDigits(self, num: int) -> int:
        a=num
        b=0
        while num>0:
            c=num%10
            if a%c==0:
                b+=1
            num=num//10

        return b