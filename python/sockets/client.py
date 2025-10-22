import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 9999))
# when connecting i can just use localhost


client.send('Hello from client!'.encode())
print(client.recv(1024).decode())
client.close()


# clientUDP = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# clientUDP.sendto('Hello from client'.encode(), ("127.0.0.1", 8988))

# # pretty much just 2 udp sockets talking to eachother

# data, addr = clientUDP.recvfrom(1024)
# print(data.decode())

# print(clientUDP.recv(1024).decode())
