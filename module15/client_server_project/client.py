import socket

HOST = "127.0.0.1"
PORT = 5050

# Connect to the server and exchange messages
def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((HOST, PORT))
        print("Connected to server.")

        while True:
            message = input("\nEnter a message: ")

            if not message:
                continue

            client_socket.sendall(message.encode())

            if message.lower() == "quit":
                break

            data = client_socket.recv(4096)

            if not data:
                print("The server closed the connection.")
                break

            print(f"Server response: {data.decode()}")

    except ConnectionRefusedError:
        print("Unable to connect to the server.")
        print("Make sure the server is running and try again.")

    except OSError:
        print("A connection error occurred.")

    except KeyboardInterrupt:
        print("\nClient stopped.")

    finally:
        client_socket.close()
        print("Disconnected from server.")

start_client()