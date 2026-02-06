from Person import Person
from Section import Transcript

class Student(Person):
    numCourses = 0
    #courses: list[str] = []
    #grades: list[int] = []
    def __init__(self,name:str,address:str,):
        super().__init__(name,address)
        self.numCourses = 0
        #self.courses = []
        #self.grades = []
        self.transcript = Transcript()
    def addCourseGrade(self,course:str,grade:int):
        self.numCourses += 1
        #self.courses.append(course)
        #self.grades.append(grade)
        self.transcript.addEntry(course, grade)
    def toString(self):
        pass
    def printGrades(self):
        pass
    def getAverageGrade(self)->float:
        '''
        total = 0
        for grade in self.grades:
            total += grade
        total = total/len(self.grades) 
        return total
        '''

Christian = Student("Christian","Virginia")
print(Christian.getName())
Christian.setAddress("California")
print(Christian.getAddress())

        
