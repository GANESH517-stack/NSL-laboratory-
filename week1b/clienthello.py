
import socket

HOST = '127.0.0.1'
PORT = 12345

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client_socket.connect((HOST, PORT))

    client_socket.sendall("Hello from Client".encode('utf-8'))

    data = client_socket.recv(1024).decode('utf-8')

    print(f"Received from server: {data}")

    client_socket.close()

start_client()
