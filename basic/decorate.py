def decorate_function2(original_function):
    def decorated_function(*args, **kwargs):
        print(f"decorated_function")
        original_function(*args, **kwargs)
    return decorated_function
@decorate_function2
def func():
    print("func")
func()
def func2():
    print("func2")
f=decorate_function2(func2)
f()