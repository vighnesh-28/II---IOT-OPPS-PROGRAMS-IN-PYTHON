# Area of circle using oops
import math

class rect:
    def __init__(self,L,B):
        self.L = 6
        self.B = 5

    def arearect(self):
        return self.L *self.B

#driver code
L,B=int(input("enter L,B"))

t=rect(6,5)

a=t.arearect()

print("area of rect",a)
