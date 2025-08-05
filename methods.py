"""
# Recursion

def reverse_string(s):
    if len(s)==0:
        return " "
    else:
        return s[::-1]
    
print(reverse_string("chatgpt"))

"""

# Method Overloading

class Calculator:
    def add (self,a=0,b=0,c=0):
        return a+b+c
calc=Calculator()
print(calc.add(2,3))
print(calc.add(2,3,4))
print(calc.add(2))

# Method Overriding

class Bank():
    def intrest_rate(self):
        return 5
    
class SBI(Bank):
    def intrest_rate(self):
        return 6
class HDFC(Bank):
    def intrest_rate(self):
        return 7
b=Bank()
print("Bank Rate :",b.intrest_rate())
s=SBI()
print("Bank Rate :",s.intrest_rate())
h=HDFC()
print("Bank Rate :",h.intrest_rate())

     