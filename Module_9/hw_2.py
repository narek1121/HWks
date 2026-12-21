class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Меня зовут {self.name}, мне {self.age} лет"

class Student(Person):
    def __init__(self, name, age, level):
        super().__init__(name, age)
        self.level = level

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

student = Student("Anna", 20, "B2")
teacher = Teacher("Ivan", 35, "English")
print(student.introduce(), student.level)
print(teacher.introduce(), teacher.subject)
