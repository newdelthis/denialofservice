import socket

connections = []

for i in range(50):
    try:
        s = socket.socket()
        s.connect(("server", 9999))
        connections.append(s)
        print("Opened connection", i+1)
    except:
        print("Failed at", i+1)

input("Connections open. Press Enter to close...")