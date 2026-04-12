class Person:
    a,b=0,0
    @classmethod
    def print_cls(cls):
        print(cls.a,cls.b)
    @staticmethod
    def print_str():
        print(Person.a,Person.b)
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def print_info(self):
        print(f"Name: {self.name}, Age: {self.age}")
class Student(Person):
    def __init__(self, name, age, score):
        super().__init__(name, age)
        self.score = score
    def __print_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Score: {self.score}")
a=Person("A", 20)
b = Person("B", 30)
c = Person("C", 40)
d = Student("D", 40,10)
print(Person.__dict__)
print(a.__dict__)
print(Student.__dict__)
print(d.__dict__)
d.__dict__["score"]=10000
Person.print_cls()
Person.print_str()
print(d.__init__)


