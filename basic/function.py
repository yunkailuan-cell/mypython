def func_inner1(a,b,/,c,d,*,e):
    print(a)
    print(b)
    print(c)
    print(e)
func_inner1(1,3,c=4,d=4,e=5)
