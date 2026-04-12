def view():
    print('1|添加学生信息',end=' ')
    print('2|删除学生信息',end=' ')
    print('3|修改学生信息',end=' ')
    print('4|查询学生信息',end=' ')
    print('5|查询所有学生',end=' ')
    print('6|退出')
def student_to_str(student:dict):
    return ' '.join([f'{i}={student[i]}'for i in student.keys()])
def str_to_student(str:str):
    list = str.split()
    student = {}
    for i in list:
        a,b = i.split('=')
        student[a] = b
    return student
def init(list):
    with open("students.txt","r") as f:
        for i in f.readlines():
            list.append(str_to_student(i))
def add_student(list):
    name=input("input your name:")
    age=int(input("input your age:"))
    mobile=input("input your mobile:")
    student={"name":name,"age":age,"mobile":mobile}
    list.append(student)
def del_student(list):
    name=input("input your name:")
    for i in range (len(list)):
        if list[i]["name"]==name:
            del list[i]
            print(f"student {name} has been deleted")
            return
    print("student not found")
def update_student(list):
    name=input("input your name:")
    for i in range (len(list)):
        if list[i]["name"]==name:
            age = int(input("input your age:"))
            mobile = input("input your mobile:")
            list[i]["age"] = age
            list[i]["mobile"] = mobile
            return
    print("student not found")
def view_student(list):
    if (len(list)==0):
        print("No student found")
    for i in range (len(list)):
        print(student_to_str(list[i]))
    print()
def find_student(list):
    name = input("input your name:")
    i=0
    for i in range(len(list)):
        if list[i]["name"] == name:
            print(student_to_str(list[i]))
            return
    print("student not found")
def exit_program(list):
    with open("students.txt","w") as f:
        for i in list:
            f.write(student_to_str(i)+'\n')
if __name__ == '__main__':
    list=[]
    init(list)
    map={1:add_student,2:del_student,3:update_student,4:find_student,5:view_student,6:exit_program}
    while True:
        view()
        i=int(input("input your command:"))
        map[i](list)
        if i==6:
            break








