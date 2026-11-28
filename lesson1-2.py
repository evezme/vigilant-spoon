# class Student:

#     def __init__(self):
#         self.height = 160

# first_student = Student()
# Student.__init__(self=first_student)

# class Student:
#     def __init__(self, height = 180):
#         self.height = height

# nick = Student()
# vika = Student(height=170)
# print(nick.height)
# print(vika.height)

class Student:
    amount_of_students = 0
    def __init__(self, height = 180):
        self.height = height
        Student.amount_of_students += 1

nick = Student()
vika = Student(height=170)
mark = Student()
artem = Student()
print(nick.amount_of_students)
print(vika.amount_of_students)
print(artem.amount_of_students)