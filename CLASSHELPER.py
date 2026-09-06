
from ntpath import join
import math
from datetime import datetime
import time
import os

def AddList(lta):
  total = 0
  ConvertInt = 0
  for ii in range(len(lta)):
    ConvertInt = int(str(lta[ii]))
    total += ConvertInt
  return total

class Course:
  def __init__(self,name,subject,teacher):
    self.name = name
    self.subject = subject
    self.teacher = teacher
    self.grades = []
    self.avggrades = 0

  def __repr__(self):
    if AddList(self.grades) <= 0 or len(self.grades) <= 0:
      self.avggrades = 0
    else:
      self.avggrades = AddList(self.grades)/len(self.grades)
    str = f'{self.name}, {self.subject}, {self.teacher}, {self.grades},{self.avggrades}'
    return str


class Grade:
    def __init__(self,name,points,grade):
      self.name = name
      self.points = int(points)
      self.grade = int(grade)
    def __repr__(self):
      str = f'{round((self.grade/self.points)*100)}'
      
      return str


class Courses:
  def __init__(self):
   self.courses = []

  def NewClass(self, name, subject, teacher):
    c = Course(name, subject, teacher)
    self.courses.append(c)

  def AddGrade(self, classname, nameofgrade, grade, points):
    for i in range(len(self.courses)):
      if classname.lower() == self.courses[i].name.lower():
        self.courses[i].grades.append(Grade(nameofgrade,int(points), int(grade)))
        
        print(self.courses[i].grades)
        break
  def __repr__(self):
    str = f"{self.courses}"
    return str

  def PrintStuff(self):
    for ii in range(len(self.courses)):
      print(self.courses[ii])


c = Courses()

c.NewClass('Sci','Science','Mr. PK')
c.NewClass('Eng','English','Ms. Sweeney')
while True:
  ui = input("").lower()
  if ui == "new class":
    c.NewClass(input("ClassKey:  "),input("Subject:  "),input("Teacher:  "))
    os.system("clear")
    c.PrintStuff()

  elif ui == "new grade":
    c.AddGrade(input("ClassKey: ").lower(),input("Name of Grade:  ").lower(),int(input("Grade Recieved: ")),int(input("Points Worth: ")))
    os.system("clear")
    c.PrintStuff()

  elif ui == "clear":
    os.system("clear")

  elif ui == "show":
    c.PrintStuff()
