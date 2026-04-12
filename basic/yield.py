def cout(n):
    while(True):
      yield n*2
      yield n+1
      n=n-1
      if(n<0):
         return
f=cout(40)
while True:
    try:
        print(next(f))
    except StopIteration:
        print("StopIteration")
        break