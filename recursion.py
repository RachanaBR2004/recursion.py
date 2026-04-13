"""def fact(a):
    if(a==0):
        return 0
    else:
        return a+fact(a-1)
print(fact(5))"""

"""def abcd(a):
    a.append(11)
    print(a)
    print(f"min value is {min(a)}")
    print(f"max value is {max(a)}")

abcd([1,2,3,4])"""

def calculate(a):
    d=0
    n=len(a)
    for i in a:
        d=d+i
        avg=d/n
    return avg
x=list(int(x)for x in range(1,11))
print("x=",x)

    

