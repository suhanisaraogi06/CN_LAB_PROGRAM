
import socket

serverName = "127.0.0.1"
serverPort = 12530

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

clientSocket.connect((serverName, serverPort))

filename = input("Enter file name: ")

clientSocket.sendall((filename + "\n").encode())

filecontents = b""

while True:
    data = clientSocket.recv(1024)

    if not data:
        break

    filecontents += data

print("\nFrom Server:")

print(filecontents.decode())

clientSocket.close()
