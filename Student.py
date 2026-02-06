from Person import Person

class Student(Person):
    def __init__(self,name:str,address:str):
        super().__init__(name,address)
        self.numCourses = 0
        self.courses: list[str] = []
        self.grade: list[int] = []
    def addCourse(self,course:str)->None:
        self.numCourses += 1
        self.courses.append(course)
    def isenrolled(self):
        return self.numCourses > 0 and self.courses and self.grade
        

        
