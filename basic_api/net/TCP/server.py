import socket
if __name__ == '__main__':
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('127.0.0.1', 8080))
    s.listen(10)
    print('Waiting for connection...')
    while True:
        conn, addr = s.accept()
        data = conn.recv(1024)
        print("收到：",data.decode("utf-8"))
        conn.send(f"TCP服务端已收到{addr}".encode("utf-8"))
        print(addr[0])
        print(addr[1])
        conn.close()