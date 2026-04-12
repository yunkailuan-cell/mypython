import socket
import threading
def udp_client():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    for data in [b'Michael', b'Tracy', b'Sarah']:
        s.sendto(data, ('127.0.0.1', 9999))
        print(s.recv(1024).decode('utf-8'))
    s.close()
def udp_server():
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    s.bind(('127.0.0.1',9999))
    i=0
    while True:
        data,addr=s.recvfrom(1024)
        print("server receive:",data.decode("utf-8"))
        i+=1
        s.sendto(f'Hello,client {i}'.encode("utf-8"),addr)
if __name__ == '__main__':
    t1=threading.Thread(target=udp_server)
    t2=threading.Thread(target=udp_client)
    t1.start()
    t2.start()



