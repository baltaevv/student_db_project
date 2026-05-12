class Student:
    def __init__(self, first_name, last_name, age, email, course="Python", grade=0.0, id=None):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.course = course
        self.grade = grade

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.course} ({self.grade})" 