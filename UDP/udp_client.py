
import socket

serverName = "127.0.0.1"
serverPort = 12000

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

filename = input("Enter file name: ")

clientSocket.sendto(
    filename.encode(),
    (serverName, serverPort)
)

filecontents, serverAddress = clientSocket.recvfrom(2048)

print("\nFrom Server:", filecontents.decode())

clientSocket.close()
