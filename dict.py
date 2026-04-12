def dict_new(s:str)->dict:
    list=s.split(",")
    print(list)
    dict={}
    for item in list:
        a,b=item.split('=')
        dict[a.strip()]=b.strip()
    return dict
if __name__=='__main__':
    s=input('Enter a string ')
    dict=dict_new(s)
    print(dict)