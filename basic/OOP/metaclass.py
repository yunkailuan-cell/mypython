class meta(type):
    def __new__(cls, name, bases, attrs):
        attrs["age"]="age2"
        attrs["describe"]=lambda self,n:print(self.age,n+2)
        print(f"cls={cls}, name={name}, bases={bases}, attrs={attrs}")
        return type.__new__(cls, name, bases, attrs)
    def __init__(cls, name, bases, attrs):
        type.__init__(cls, name, bases, attrs)
        print(f"cls={cls}, name={name}, bases={bases}, attrs={attrs}")
class A(metaclass=meta):
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def des(self,n):
        print(self.age,n)
a=A("Alice", 20)
a.describe(100)

