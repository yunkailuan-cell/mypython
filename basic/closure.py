def func_out():
    a=0
    def func_inner1():
        nonlocal a
        a+=1
        print(a)
    def func_inner2():
        nonlocal a
        a+=2
        print(a)
    def func_inner3():
        nonlocal a
        a+=3
        print(a)
    def func_inner4():
        nonlocal a
        a+=4
        print(a)
    return [func_inner1,func_inner2,func_inner3,func_inner4]
f=func_out()
print(f)