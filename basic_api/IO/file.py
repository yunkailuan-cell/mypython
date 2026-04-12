def read():
    i=1
    with open("test.txt", "r", encoding='utf-8') as f:
        for line in f.readlines():
            print(i,line,sep=": ")
            i=i+1
    print()
    # with open("test.txt", "r", encoding='utf-8') as f:
    #     print(f.read())
    # list=[]
    # with open("test.txt", "r", encoding='utf-8') as f:
    #     while True:
    #         a=f.read(1)
    #         if a:
    #           list.append(a)
    #         else:
    #             break
    # print(list,end="\n")
def write():
    with open("test.txt", "w", encoding='utf-8') as f:
        f.write("aaaa\n")
        f.writelines(["bbbb","cccc\n"])
        f.writelines("广泛豆腐干\n")
if __name__ == '__main__':
    write()
    read()