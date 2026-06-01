count = 100
# while count<=100:
#     print(count)
#     count+=1

# while count>=1:
#     print(count)
#     count-=1

i = 0
list = [1,4,9,16,25,36,49,64,81,100]
# while i<len(list):
#     print(list[i])
#     i+=1

# while i<len(list):
#     if(list[i]==49):
#         print(i)
#         break
#     else:
#         i+=1

# for el in list:
#     print(el)

# x = 25
# for el in list:
#     if(el==x):
#         print("Found!")
#         break
#     else:
#         print("finding...")

# for el in range(5):
#     print(el)

# for i in range(2, 11, 2):
#     print(i)

# for i in range(1, 101):
#     print(i)


    
# for i in range(100, 0, -1):
#     print(i)

# n = int(input("Enter the number : "))
# for i  in range(11):
#     print(n*i)

n = int(input("Enter the number : "))
# sum = 0
# i=1
# while(i<=n):
#     sum+=i
#     i+=1
# print(sum)

fact = 1
for i in range(1, n+1):
    fact*=i

print(fact)