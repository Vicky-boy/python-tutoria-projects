class student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age 
        self.grade = grade # 0-100

    def get_grade(self):
        return self.grade

class course:
    def __init__(self, c_name, max_student):
        self.name = c_name
        self.max_student = max_student
        self.student = []

    def add_student(self, student):
        if len(self.student) < self.max_student:
            self.student.append(student)
            return 'done'
        else:
            return False 

    def get_average_grade(self):
        value = 0
        for student in self.student:
            value += student.get_grade()

        return value / len(self.student)

s1 = student( 'victor', 20 ,95)
s2 = student( 'john', 23 , 85)
s3 = student( 'luck' , 21, 76)

course = course('math' , 2)

print(course.add_student(s1))
print(course.add_student(s2))
print(course.add_student(s3))

print(course.student[1].grade)
print(course.get_average_grade())