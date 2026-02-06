from Person import Person
class Teacher(Person):
    def __init__(self,name:str,address:str):
        super().__init__(name,address)
        self.numCourses = 0
        self.courses = []
