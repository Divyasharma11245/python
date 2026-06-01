# class Student:
#     def __init__(self, fullname):
#         self.name = fullname
#         print(fullname)


class Student:
    def __init__(self, name, chem, math, phy, eng, hin):
        self.name = name
        self.chem = chem
        self.math = math
        self.phy = phy
        self.eng =  eng
        self.hin = hin

    def findAvg(self):
        sum = self.chem+self.math+self.phy+self.eng+self.hin
        avg = sum/5
        return avg

s1 = Student("Divya", 95, 94, 79, 84, 88)
average = s1.findAvg()
print(average)

