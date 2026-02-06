from Person import Person
from Section import Course

class Teacher(Person):
    numCourses = 0
    courses: list[Course] = []

    def __init__(self,name:str,address:str):
        super().__init__(name,address)
        self.numCourses = 0
        self.courses = []
    def toString(self):
        pass
    def addCourse(self,course:Course)->bool:
        if course in self.courses:
            return False
        else:
            self.courses.append(course)
            self.numCourses += 1
            return True
    def removeCourse(self,course:Course)->bool:
        if course in self.courses:
            self.courses.remove(course)
            self.numCourses -= 1
            return True
        else:
            return False
    