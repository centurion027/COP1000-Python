# Multithreaded Client/Server Message Application

## Description
This project demonstrates communication between a client and a server using Python sockets. The server can handle multiple clients at the same time using multithreading.

## Project Files
- server.py: Starts the server, accepts client connections, receives messages, and sends responses.
- client.py: Connects to the server and allows the user to send messages and receive responses.

## How Client/Server Communication Works
The server listens for incoming connections using an IP address and port number. The client connects to the server using the same IP address and port number.

When the user enters a message, the client encodes the message into bytes and sends it to the server. The server decodes the message, displays it, and sends a response back to the client.

## Multithreading
The server creates a separate thread for each connected client. This allows multiple clients to communicate with the server at the same time without having to wait for another client to disconnect.

## How to Run the Project
1. Open a terminal in the project folder.
2. Run `python server.py`.
3. Open another terminal.
4. Run `python client.py`.
5. Enter messages to send to the server.
6. Open a third terminal and run `python client.py` to connect another client.
7. Enter `quit` to disconnect a client.
8. Stop the server when finished.

## Python Concepts Used
- Variables
- User input
- Conditional statements

- Loops
- Functions
- Exception handling
- Socket programming
- Encoding and decoding
- Multithreading

## Testing
- Successful connections: Connected a client to the server.
- Multiple messages: Sent several messages and verified that the server received them.
- Disconnection: Disconnected both clients without stopping the server.
- Connection errors: Stopped the server and attempted to connect. The client displayed an error message.
- Multiple clients: Connected two clients at the same time and sent messages from both clients.
