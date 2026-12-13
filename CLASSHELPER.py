import json
from ntpath import join
import math
from datetime import datetime
import time
import os


# weighted grades
# in json file
# user defined (ie 20% homework, 40% tests, 40% behavioral stuff)
# check if total % is 100 (if isnt, set last thing to the amount to make 100)
# make Class Grades have new category of homework/tests/pels/etc
# 

def AddList(lta):
    total = 0
    ConvertInt = 0
    for ii in range(len(lta)):
        ConvertInt = int(str(lta[ii]))
        total += ConvertInt
    return total

# def avg(listpoints, listgrades):
#     p = 0
#     g = 0
#     if isinstance(listpoints, list):
#         p = AddList(listpoints)
#         g = AddList(listgrades)
#     else:
#         p = listpoints
#         g = listgrades
#     return g/p
        



class Course:
    def __init__(self, name, subject, teacher, pog):
        self.name = name
        self.subject = subject
        self.teacher = teacher
        self.grades = []
        self.avggrades = float(0)
        self.pog = []
        

    def __repr__(self):
        listpoints = 0
        listgrades = 0
        if AddList(self.grades) <= 0 or len(self.grades) <= 0:
            self.avggrades = 0
        else:
            for ii in range(len(self.grades)):
                listpoints += self.grades[ii].points
                listgrades += self.grades[ii].grade
            self.avggrades = round(5)
            # check
        str = f"{self.name}, {self.subject}, {self.teacher}, {self.grades},{self.avggrades}"
        return str
      
    def WGC(self):
      # weighted grade calculator
      weighttypes = []
      weights = []
      
      for i in range(len(self.pog)):
        if i %2 == 0:
          weights.append(self.pog[i])
        else:
          weighttypes.append(self.pog[i])

      for j in range(len(self.grades)):
        for g in range(len(weighttypes)):
          if self.grades[j].pog == weighttypes[g]:
            self.grades[j] = self.grades[j]*(weights[g]/100)
      return self.grades



class Grade:
    def __init__(self, name, points, grade, pog):
        # pog stands for part of grade, as in weighted average grade
        self.name = name
        self.points = int(points)
        self.grade = int(grade)
        self.pog = pog

    def __repr__(self):
        str = f"{round((self.grade / self.points) * 100)}"

        return str




class CourseEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Courses):
            js = {"class": []}
            for course in obj.courses:
                js["class"].append(
                    {
                        "Name": course.name,
                        "Teacher Name": course.teacher,
                        "Subject": course.subject,
                        "Grades": [],
                    }
                )
                for grade in course.grades:
                    js["class"][-1]["Grades"].append(
                        {
                            "Name": grade.name,
                            "Grade": grade.grade,
                            "Points Worth": grade.points,
                            "Due Date": "",
                        }
                    )
            return js
        return super().default(obj)




class Courses:
    def __init__(self):
        self.courses = []

    def NewClass(self, name, subject, teacher, pog):
        c = Course(name, subject, teacher, pog)
        self.courses.append(c)

    def DeleteClass(self, ClassDelete):
        for ii in range(len(self.courses)):
            if self.courses[ii].name.lower() == ClassDelete.lower():
                self.courses.pop(ii)
                break

    def AddGrade(self, classname, nameofgrade, grade, points, pog):
        # as i said, pog stands for part of grade
        for i in range(len(self.courses)):
            if classname.lower() == self.courses[i].name.lower():
                self.courses[i].grades.append(
                    Grade(nameofgrade, int(points), int(grade), pog)
                )
                break

    def DeleteGrade(self, classname, nameofgrade):
        
        for ii in range(len(self.courses)):  
            if classname.lower() == self.courses[ii].name.lower():
                for i in range(len(self.courses[ii].grades)):
                    if self.courses[ii].grades[i].name.lower() == nameofgrade.lower():
                        self.courses[ii].grades.pop(i)

    def __repr__(self):
        str = f"{self.courses}"
        return str

    def ShowClass(self, ClassName):
        for ii in range(len(self.courses)):
            if self.courses[ii].name.lower() == ClassName:
                os.system("clear")
                print(self.courses[ii])
                print()
                for i in range(len(self.courses[ii].grades)):
                    print(
                        self.courses[ii].grades[i].name,
                        str(self.courses[ii].grades[i].grade)+
                        "/"+
                        str(self.courses[ii].grades[i].points),
                        str(round(
                            self.courses[ii].grades[i].grade
                            / self.courses[ii].grades[i].points
                            * 100
                        ))+
                        "%",
                    )

    def PrintStuff(self):
        for ii in range(len(self.courses)):
            print(self.courses[ii])

    def LoadData(self, filename):
        data = {}
        with open(filename, "r") as file:
            data = json.load(file)
        data = data["class"]
        for ii in range(len(data)):
            course = data[ii]
            self.NewClass(
                course["Name"], 
                course["Subject"], 
                course["Teacher Name"],
                course["Parts of Grade"],
            )
            if len(course["Grades"]) > 0:
                for i in range(len(course["Grades"])):
                    grade = course["Grades"][i]
                    self.AddGrade(
                        course["Name"],
                        grade["Name"],
                        grade["Grade"],
                        grade["Points Worth"],
                        grade["Part of Grade"]
                    )

    def WriteData(self, filename):
        data = {}
        with open(filename, "w") as f:
          json.dump(self, f, cls=CourseEncoder)            
        # with open(".json","w") as file:
        # classdata = self.__dict__
        # print(classdata)
        # json.dump(classdata, file, indent = 4)


# if __name__ == "__main__":

c = Courses()

# c.NewClass('Sci','Science','Mr. PK')
# c.NewClass('Eng','English','Ms. Sweeney')



# c.LoadData("data.json")
while True:
    ui = input("").lower()
  
    if ui == "new class":
      noc = input("Name of Class:  ")
      subject = input("Subject:  ")
      teacher = input("Teacher:  ")
      pogui = input("Parts of Grade:  ")
      pog = []
      while pogui != "":
          pog.append(pogui)
          pogui = input("Percentage:  ")
          pog.append(int(pogui))
      c.NewClass(noc, subject, teacher,pog)
      os.system("clear")
      c.PrintStuff()

    elif ui == "delete class":
      c.DeleteClass(input("Class to Delete:  ").lower())
      os.system("clear")
      c.PrintStuff()
      
    elif ui == "new grade":
      c.AddGrade(
        input("Class: ").lower(),
        input("Name of Grade:   "),
        int(input("Grade Recieved:  ")),
        int(input("Points Worth: ")),
        input("Part of Grade:  ")
        )
      os.system("clear")
      c.PrintStuff()
      

    elif ui == "delete grade":
      c.DeleteGrade(input("What Class?  ").lower(), input("Name of Grade  ").lower())

    elif ui == "show class":
      c.ShowClass(input("What Class?  ").lower())

    elif ui == "clear":
      os.system("clear")

    elif ui == "show" or ui == "":
      os.system("clear")
      c.PrintStuff()

    
    c.WriteData("data.json")