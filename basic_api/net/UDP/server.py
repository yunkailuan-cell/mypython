import socket
if __name__ == '__main__':
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    s.bind(('127.0.0.1',8080))
    print("UDP Server started on port 8080")
    while True:
        data, addr = s.recvfrom(1024)
        print("Client send:",data.decode("utf-8"),addr)
        s.sendto("Hello World".encode("utf-8"),addr)
