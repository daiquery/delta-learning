import socket

# server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # sockets are just communication/connection endpoints!
# # internet, TCP (stream), UDP (dgram)
# server.bind(('0.0.0.0', 9999))
# # 0.0.0.0 gets private ip automatically

# server.listen(5)

# while True:
#     client, addr = server.accept()

#     print(client.recv(1024).decode())
#     client.send('Hello From Server'.encode())

#UDP


serverUdp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
serverUdp.bind(('0.0.0.0', 9999))


while True:
    data, addr = serverUdp.recvfrom(1024) # i get some data from somebody!
    print(data.decode()) # i decode the data i got!
    serverUdp.sendto('Hello from Server'.encode(), addr) #return 2 sender