import socket
if __name__ == '__main__':
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    msg="Hello UDP"
    s.sendto(msg.encode(),("127.0.0.1",8080))
    data, addr = s.recvfrom(1024)
    print("Server response",data.decode("utf-8"),addr)
    s.close()