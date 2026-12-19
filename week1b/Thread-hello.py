
import socket
import threading

HOST = '127.0.0.1'
PORT = 12345

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)

    print(f"Server started. Listening on {HOST}:{PORT}")

    while True:
        conn, addr = server_socket.accept()
        print(f"Connection established with {addr}")

        data = conn.recv(1024).decode('utf-8')

        if data:
            print(f"Received from client: {data}")
            conn.sendall("Hello from Server".encode('utf-8'))

        conn.close()
        break

    server_socket.close()

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client_socket.connect((HOST, PORT))

    client_socket.sendall("Hello from Client".encode('utf-8'))

    data = client_socket.recv(1024).decode('utf-8')

    print(f"Received from server: {data}")

    client_socket.close()

if __name__ == "__main__":
    server_thread = threading.Thread(target=start_server)
    server_thread.start()

    start_client()

    server_thread.join()
