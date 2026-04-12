import socket
import threading
def client():
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.connect(("127.0.0.1",8080))
    s.send("Hello TCP Server".encode("utf-8"))
    data=s.recv(1024)
    print("Server reponse",data.decode("utf-8"))
    s.close()
def server():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1",8080))
    s.listen(5)
    while True:
        conn,addr=s.accept()
        data=conn.recv(1024)
        print("server收到：",data.decode("utf-8"))
        conn.send(f"TCP服务端已收到{addr}".encode("utf-8"))
        conn.close()
if __name__ == '__main__':
    t1=threading.Thread(target=server)
    t2=threading.Thread(target=client)
    t3=threading.Thread(target=client)
    t4=threading.Thread(target=client)
    t1.start()
    t2.start()
    t3.start()
    t4.start()

