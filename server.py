import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("localhost", 12345))

print("UDP Server is running...")

while True:
    message, address = server.recvfrom(1024)

    message = message.decode()

    print("Client:", message)

    reply = "Message received by server"

    server.sendto(reply.encode(), address)