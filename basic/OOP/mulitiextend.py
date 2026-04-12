class A:
    pass
class B(A):
    pass
class C(A):
    pass
class D(B,C):
    pass
class E(D,A):
    pass
class F(E,D):
    pass
class G(F):
    pass
g=G()
print(G.__mro__)
print(G.mro())