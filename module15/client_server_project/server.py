import socket
import threading

HOST = "127.0.0.1"
PORT = 5050

# Handle communication with a connected client
def handle_client(client_socket, address):
    print(f"Client connected from: {address[0]}")
    print(f"Client port: {address[1]}")
    print(f"Active Connections: {threading.active_count() - 1}")

    try:
        while True:
            data = client_socket.recv(4096)

            if not data:
                break

            message = data.decode()

            if message.lower() == "quit":
                break

            print(f"Received from {address}: {message}")

            response = "Message received: " + message
            client_socket.sendall(response.encode())

    except OSError:
        print("Client connection error.")

    finally:
        client_socket.close()
        print(f"Client disconnected: {address}")

# Start the server and accept connections
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        server_socket.bind((HOST, PORT))
        server_socket.listen()

        print("Server started.")
        print("Waiting for connections...")

        while True:
            client_socket, address = server_socket.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(client_socket, address),
                daemon=True
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nServer stopped.")

    except OSError:
        print("Server error. The port may be unavailable.")

    finally:
        server_socket.close()

start_server()