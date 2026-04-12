def josph(l:list,k:int)->None:
    i=0
    while len(l)>1:
        i+=k-1
        i%=len(l)
        print(l[i])
        del l[i]
        print(l)
if __name__=="__main__":
    i=90
    for i in range(10):
        if(i==8):
            break
    print(i)

