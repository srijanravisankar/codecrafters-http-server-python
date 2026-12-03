import socket


def main():
    print("Logs from your program will appear here!")

    # makes a listening socket to listen to client
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)

    while True:
        client_socket, _client_address = server_socket.accept()

        request = client_socket.recv(1024).decode()  # decode bytes to str
        print(request.split("\r\n"))

        request_line = request.split("\r\n")[0]
        request_target = request_line.split(" ")[1]
        print(request_target)

        if request_target == "/":
            response = b"HTTP/1.1 200 OK\r\n\r\n"  # encode str to bytes
        elif request_target.startswith("/echo/"):
            echo = request_target.split("/")[-1]

            status_line = "HTTP/1.1 200 OK\r\n"
            response_headers = (
                f"Content-Type: text/plain\r\nContent-Length: {len(echo)}\r\n\r\n"
            )
            response_body = echo

            response = (status_line + response_headers + response_body).encode()
        else:
            response = b"HTTP/1.1 404 Not Found\r\n\r\n"

        client_socket.sendall(response)
        client_socket.close()


if __name__ == "__main__":
    main()
