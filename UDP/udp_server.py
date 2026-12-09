
import socket
import os

serverPort = 12000

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
serverSocket.bind(("127.0.0.1", serverPort))

print("The server is ready to receive")

while True:
    data, clientAddress = serverSocket.recvfrom(2048)

    filename = data.decode().strip()

    try:
        filepath = os.path.join(
            os.path.dirname(__file__),
            os.path.basename(filename)
        )

        with open(filepath, "r") as file:
            filecontents = file.read(2048)

        serverSocket.sendto(filecontents.encode(), clientAddress)

        print("File contents sent successfully")

    except FileNotFoundError:
        serverSocket.sendto(b"File not found", clientAddress)

