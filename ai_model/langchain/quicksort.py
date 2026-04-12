import random


def quicksort(l:list,a:int,b:int):
    i=a;j=b
    if i>=j:
        return
    while i<j:
        while i<j and l[i]<l[j]:
            i=i+1
        if i<j:
            l[i],l[j]=l[j],l[i]
            j=j-1
        while i<j and l[i]<l[j]:
            j=j-1
        if i<j:
            l[i],l[j]=l[j],l[i]
            i=i+1
    quicksort(l,a,i-1)
    quicksort(l,i+1,b)
if __name__=="__main__":
    list=[random.randint(1,100) for i in range(10)]
    print(list)
    quicksort(list,0,len(list)-1)
    print(list)


