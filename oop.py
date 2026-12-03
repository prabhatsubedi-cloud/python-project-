class Student:
    def __init__(self,name , grade):
        self.name = name
        self.grade = grade

    def get_info(self):
        return f" My Name is {self.name} and grade is {self.grade}"

    def is_passsed(self):
        if self.grade >=60:
            return True
        else:
            return False

#object
s1 = Student(name="Suraj",grade=70)
s2 = Student(name="Hari",grade=20)
s3 = Student(name="Ram",grade=10)


print (s1.get_info())
print (s2.get_info())
print (s3.get_info())

print(s1.is_passsed())