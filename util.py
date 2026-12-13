import json
from CLASSHELPER import Courses

def LoadData():
  data = {}
  with open("data.json","r") as file:
    data = json.load(file)
  # print("loading")
  
  courses = Courses()
  data = data["class"]
  for ii in range(len(data)):
    course = data[ii]
    courses.NewClass(course["Class Key"], course["Subject"], course["Teacher Name"])
    if len(course["Grades"]) > 0:
      for i in range(len(course["Grades"])):
        grade = course["Grades"][i]
        courses.AddGrade(course["Class Key"], grade["Name"], grade["Grade"], grade["Points Worth"])
  return (courses)
  # return ata



print(LoadData())