
import socket
import os

serverName = "127.0.0.1"
serverPort = 12530

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serverSocket.bind((serverName, serverPort))
serverSocket.listen(1)

print("The server is ready to receive")

while True:
    connectionSocket, addr = serverSocket.accept()

    print("Connected to client:", addr)

    try:
        filename = b""

        while not filename.endswith(b"\n"):
            data = connectionSocket.recv(1)

            if not data:
                break

            filename += data

        filename = filename.decode().strip()

        if not filename:
            continue

        # Access files from the server's directory only
        filepath = os.path.join(os.path.dirname(__file__), os.path.basename(filename))

        if os.path.isfile(filepath):
            with open(filepath, "rb") as file:
                filecontents = file.read()

            connectionSocket.sendall(filecontents)
            print("File contents sent successfully")

        else:
            connectionSocket.sendall(b"File not found")

    except Exception as e:
        print("Error:", e)

    finally:
        connectionSocket.close()

serverSocket.close()
