import socket

# server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# server.bind(("0.0.0.0", 9999))
# server.listen(3)

# while True:
#     client, addr = server.accept()
#     print(f"[+] Client connected: {addr[0]}")
#     print(client.recv(1024).decode())
#     client.send("Goodbye from server!".encode())

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("0.0.0.0", 8888))

while True:
    data, addr = server.recvfrom(1024)
    print(data.decode())
    server.sendto("Hi this is the server thanks for stopping by".encode(), addr)