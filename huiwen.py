def oddhw(a,h):
    if h==1:
       return int(a+a[-2::-1])
    else:
       return int(a+a[::-1])
def hw(a):
    s=str(a)
    left=int(s[0:(len(s)+1)//2])
    list=[]
    h=len(s)%2
    list.append(oddhw(str(left),h))
    list.append(oddhw(str(left+1),h))
    list.append(oddhw(str(left-1),h))
    min=abs(list[0]-a)
    j=list[0]
    for i in list:
        if abs(i-a)<min:
            min=abs(i-a)
            j=i
    return j
if __name__=='__main__':
    i=int(input("input"))
    print(hw(i))


