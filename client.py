import socket

HOST = '0.0.0.0'
PORT = 9090



client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((HOST,PORT))


client.send('hi there '.encode('utf-8'))
print(client.recv(1024).decode('utf-8'))
