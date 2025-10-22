import socket

# client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# client.connect(('127.0.0.1', 9999))
# client.send("Hello!".encode())
# print(client.recv(1024).decode())
# client.close()

# udp. keyword, connectionless. because no connection is established (.connect()) i will be using sendto and recvfrom


client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.sendto("this is a udp client".encode(), ("127.0.0.1", 8888))
data, addr = client.recvfrom(1024)
print(data.decode())

