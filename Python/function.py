# calculate sum function
def sum(a,b):
    s=a+b
    return s

print(sum(3,50))

"""

#Average of 3 number
n1 = int(input("n1:"))
n2 = int(input("n2:"))
n3 = int(input("n3:"))

def avg(n1,n2,n3):
    average = (n1+n2+n3)/3
    return average

output = avg(n1,n2,n3)
print("average = ", output)

"""

# QUES WAF to print the length of a list
list = [1,2,3,4,5,6,7,8]
def list_len(l):
    return len(l)   

print("length is:",list_len(list))       

print("DHIRAJ",end=" ")  # to print in a single line
print("Kumar")

#QUES WAF to print the factorial of n
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact = fact*i
    return fact

print("factorial is:",factorial(7))

#QUES if a number is odd return a "ODD" else return "EVEN"
def odd_even(n):
    if(n%2 == 0):
        return "EVEN"
    else:
        return "ODD"

print(odd_even(5009))    