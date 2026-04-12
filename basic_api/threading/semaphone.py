import random
import threading
import time
class semaphore2:
    def __init__(self,n):
        self.Lock = threading.Lock()
        self.n=n
        self.condition = threading.Condition(self.Lock)
    def ac(self):
        self.Lock.acquire()
        if self.n<=0:
            self.condition.wait()
        self.n-=1
        self.Lock.release()
    def re(self):
        self.Lock.acquire()
        self.n+=1
        self.condition.notify_all()
        self.Lock.release()
list=[]
m=semaphore2(1)
full=semaphore2(0)
empty=semaphore2(30)
def producer():
    while True:
        empty.ac()
        m.ac()
        count=random.randint(1,10)
        print(f"producer produce count:{count}")
        list.append(count)
        print(list)
        m.re()
        full.re()
        time.sleep(random.randint(1,10)*0.2)
def consumer():
    while True:
        full.ac()
        m.ac()
        data=list[0]
        del list[0]
        print(f"consumer consume data:{data}")
        print(list)
        m.re()
        empty.re()
        time.sleep(random.randint(1,10)*0.2)
if __name__ == '__main__':
    t1=threading.Thread(target=producer)
    t2=threading.Thread(target=consumer)
    t1.start()
    t2.start()






