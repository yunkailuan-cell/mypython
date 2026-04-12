class A:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    def des(self,n):
        print(self.__name,n)
        print(self.__age)
        print(self._A__name)
a=A("Alice", 20)
a.des("Bob")
print(a._A__name)

