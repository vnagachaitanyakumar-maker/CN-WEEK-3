import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    message = input("Enter message: ")

    client.sendto(message.encode(), ("localhost", 12345))

    reply, address = client.recvfrom(1024)

    print("Server:", reply.decode())

    if message.lower() == "exit":
        break

client.close()