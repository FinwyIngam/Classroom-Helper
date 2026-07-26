from ntpath import join
import math
from datetime import datetime
import time

class Course:
  def __init__(self,name,subject,teacher):
    self.name = name
    self.subject = subject
    self.teacher = teacher
    self.avggrade = 0
    self.grades = []

  def __repr__(self):
    str = f'{self.name}, {self.subject}, {self.teacher}, {self.grades}'
    return str
class Grade:
    def __init__(self,points,grade):
      self.points = points
      self.grade = grade
    def __repr__(self):
      str = f'{self.grade}/{self.points}'
      return str

class Courses:
  def __init__(self):
   self.courses = []
  def NewClass(self, name, subject, teacher):
    c = Course(name, subject, teacher)
    self.courses.append(c)

  def AddGrade(self, classname, grade, points):
    for i in range(len(self.courses)):
      if classname == self.courses[i].name:
        self.courses[i].grades.append(Grade(points, grade))
        break
  def __repr__(self):
    str = f"{self.courses}"
    return str


c = Courses()
c.NewClass('Sci','Science','Mr. PK')
c.NewClass('Eng','English','Ms. Sweeney')
c.AddGrade('Sci', 8, 10)
c.AddGrade('Sci',6,8)
c.AddGrade('Eng',4,5)
print(c)