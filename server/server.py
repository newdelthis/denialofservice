import socket
import time

s = socket.socket()
s.bind(("0.0.0.0", 9999))

s.listen(2)   # small backlog (important for demo)

print("Server listening on port 9999")

while True:
    conn, addr = s.accept()
    print("Connection from", addr)
    
    time.sleep(10)
    
    conn.send(b"Hello from server\n") 
    conn.close()