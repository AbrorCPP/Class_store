# class Student:
#     count = 0
#
#     def __init__(self, name):
#         self.name = name
#         Student.count += 1
#
#     @classmethod
#     def get_count(cls):
#         return cls.count
#
# a = Student("A")
# b = Student("B")
# c = Student("C")
#
# print(Student.get_count())

# polimorfiz
# "1 metodning turli classlarda xar xil natijada bo'lishi polimorfizm deyiladi'"

class Person:
    def __init__(self,name,phone,age):
        self.name = name
        self.phone = phone
        self.age = age
    def show(self):
        print(f"Name: {self.name}, Phone: {self.phone}, Age: {self.age}")

class Student(Person):
    def __init__(self,name,phone,age,student,group_id):
        super().__init__(name,phone,age)
        self.student = student
        self.group_id = group_id

    def show(self):
        print(f"Name: {self.name}, Phone: {self.phone}, Age: {self.age}, Student: {self.student}, Group: {self.group_id}")


s1 = Person("Ali","+998914561222",45)
s2 = Student("Vali","+998914561222",4,12,32)
s1.show()
s2.show()

