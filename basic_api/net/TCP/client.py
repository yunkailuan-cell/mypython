import socket
if __name__=="__main__":
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.connect(("127.0.0.1",8080))
    s.send("Hello TCP Server".encode("utf-8"))
    data=s.recv(1024)
    print("Server reponse",data.decode("utf-8"))
    s.close()
