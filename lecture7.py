# import os
# os.remove("myFile.txt")
# f = open("myFile.txt", "r")
# data = f.read()
# print(data)
# print(type(data))

# f = open("myFile.txt", "w")
# f.write("I want to learn javaScript!")

# f = open("myFile.txt", "a")
# f.write("then i'll move to reactJs")

# with open("myFile.txt", "r") as f:
#     data = f.read()
#     print(data)
# f.close()

# with open("practice.txt" "w") as f:
#     f.write("Hi everyone\nwe are learning File I/O\nusing java\ni like programming in Java.")
#     f.close()

# f = open("practice.txt", "r+")
# # f.write("Hi everyone\nwe are learning File I/O\nusing java\ni like programming in Java.")

# data = f.read()

# new_data = data.replace("java", "Python")
# print(new_data)
# f.write(new_data)

with open("practice.txt", "r") as f:
    data = f.read()
    if(data.find("learning")!=-1):
        print("found!")
    else:
        print("not found!")
f.close()
