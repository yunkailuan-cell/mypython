import types
class A:
    def __init__(self,name):
        self.name=name
    def __call__(self, *args, **kwargs):
        print("Hi World"+self.name)
a=A('a')
b=A('b')
def printA(self):
    print("Hello World"+self.name)
def printB(self):
    print("Hi World"+self.name)
A.printA=printA
a.printA()
b.printA()
a.printB=types.MethodType(printB,a)
a.printB()

print(A.__dict__)
a()