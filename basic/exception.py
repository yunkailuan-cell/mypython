class myexception(Exception):
    def __init__(self,value):
        self.value = value
    def __str__(self):
        return repr(self.value)
try:
    raise myexception(5)
except myexception as e:
    print(e)