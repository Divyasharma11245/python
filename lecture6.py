def calc_Sum(a, b):
    sum = a+b
    print(sum)
    return sum

# calc_Sum(3,6)

# calc_Sum(5,10)

def printHello():
    print("hello!")

# printHello()

def findAvg(a, b, c):
    avg = (a+b+c)/3
    return avg

# average = findAvg(3,4,5)
# print("average is: ",average)

list = ["delhi", "noida", "gurgaon", "chennai", "mumbai", "pune"]
def print_len(list):
    print(len(list))
# print_len(list)

def print_elements(list):
    for el in list:
        print(el, end=" ")

# print_elements(list)

# n = int(input("Enter the number : "))
def find_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact*=i
    return fact

# factorial = find_fact(n)
# print("factorial of given number is :", factorial)

def convert(n):
    inr = 83*n
    return inr

# inr = convert(n)
# print(inr)

def if_odd(n):
    if(n%2==0):
        print("Even")
    else:
        print("Odd")

# if_odd(n)

#RECURSION
def show(n):
    if(n==0):
        return
    print(n, end = " ")
    show(n-1)

# show(5)


def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*fact(n-1)

fact = fact(5)
# print(fact)

def sum(a):
    if(a==0):
        return 0
    return a+sum(a-1)

# print(sum(4))

def print_list(list, idx):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list, idx+1);

list = ["apple", "mango", "litchi", "banana"]
print_list(list, 0)

