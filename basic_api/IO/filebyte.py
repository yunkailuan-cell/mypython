import struct
def write():
    with open("filebyte.txt", "wb") as f:
        f.write("ans法规的规定".encode("utf-8")+b'asddd')
def read():
    with open("filebyte.txt", "rb") as f:
        while True:
            a=f.read(4)
            if a:
                if len(a)==4:
                    print(struct.unpack("<i",a)[0])
            else:
                break
if __name__ == '__main__':
    write()
    read()