def show(n):
    if n==0:
        return 
    print(n)
    show(n-1)


print(show(5))


def prints(n):
    if n==0:
        return
    prints(n-1)
    print(n)


print(prints(5))


# factorial 
def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return fact(n-1)*n
print(fact(5))  


# Sum of first n Natural number
def sum_nat(n):
    # base case
    if n==1:
        return 1

    return n + sum_nat(n-1)

print("SUM is : ", sum_nat(6))


#print all element of a list
new_list = [1,2,3,4,5,6]

def elem(list, idx = 0):
    if idx == len(list):
        return
    print(list[idx])
    elem(list,idx+1)

elem(new_list)
