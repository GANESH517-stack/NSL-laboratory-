
import socket

def start_server():
    host = '127.0.0.1'
    port = 65432

    server_socket = None

    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind((host, port))

        print(f"Server started. Listening on {host}:{port}")

        server_socket.listen(5)
        print("Waiting for a connection...")

        while True:
            conn, addr = server_socket.accept()
            print(f"Connected by {addr}")

            try:
                while True:
                    data = conn.recv(1024)

                    if not data:
                        print("Connection closed by client.")
                        break

                    print(f"Received from Client: {data.decode()}")

                    response = "Connection established! Welcome to the server."
                    conn.sendall(response.encode())

            except Exception as e:
                print(f"An error occurred: {e}")

            finally:
                conn.close()
                print(f"Connection with {addr} closed.")

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        if server_socket:
            server_socket.close()

if __name__ == "__main__":
    start_server()
