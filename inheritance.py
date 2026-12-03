class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_info(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)

        self.grade = grade

    def get_info(self):
         super().get_info()
         print("Grade:", self.grade)

s1 = Student("Ram", 15, 86)
s2 = Student("Shyam", 18, 56)
s3 = Student("Hari", 26, 59)

s1.get_info()  
s2.get_info()  
s3.get_info()  
        
