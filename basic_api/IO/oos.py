def exception_test():
    try:
      print(1/0)
    finally:
      print("Hello World")

if __name__ == '__main__':
    try:
        exception_test()
    except ZeroDivisionError:
        print("Division by zero")
