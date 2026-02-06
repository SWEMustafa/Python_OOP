
class Section:
    def __init__(self, section_id: str):
        self.section_id = section_id

class Course:
    def __init__(self, name: str):
        self._name = name
        self.sections = [] 
    
    def addSection(self, section_id: str):
        self.sections.append(Section(section_id))

class Program:
    def __init__(self, name: str):
        self.name = name
        self.courses = [] 
    
    def addCourse(self, course: Course):
        self.courses.append(course)


class Enrollment:
    def __init__(self, course: Course, grade: int):
        self.course = course
        self.grade = grade

class Transcript:
    def __init__(self):
        self.enrollments = [] 
        
    def addEntry(self, course: Course, grade: int):
        self.enrollments.append(Enrollment(course, grade))

