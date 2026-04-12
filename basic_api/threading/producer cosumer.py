import random
import threading
import queue
import time
q=queue.Queue(maxsize=10)
def producer():
    while True:
        if not q.full():
            count = random.randint(1, 10)
            print(f"count:{count}")
            q.put(count)
            time.sleep(1.5)
def consumer():
    while True:
        if not q.empty():
            data=q.get()
            print(f"data:{data}")
            time.sleep(1)
if __name__ == '__main__':
    t1=threading.Thread(target=producer)
    t2=threading.Thread(target=consumer)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
