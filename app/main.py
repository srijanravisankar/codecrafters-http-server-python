import argparse
import socket
import threading


def handle_client(client_socket, directory):
    request = client_socket.recv(1024).decode()  # decode bytes to str

    request_header, _request_body = request.split("\r\n\r\n", 1)
    request_line = request_header.split("\r\n")[0]
    header_lines = request_header.split("\r\n")[1:]
    print("req body", _request_body)
    print("req header", request_header)
    print("req line", request_line)
    print("header lines", header_lines)

    request_target = request_line.split(" ")[1]

    user_agent = ""
    for line in header_lines:
        if line.lower().startswith("user-agent: "):
            user_agent = line[12:]
            break
    print("user agent: ", user_agent)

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
    elif request_target == "/user-agent":
        status_line = "HTTP/1.1 200 OK\r\n"
        response_headers = (
            f"Content-Type: text/plain\r\nContent-Length: {len(user_agent)}\r\n\r\n"
        )
        response_body = user_agent

        response = (status_line + response_headers + response_body).encode()
    elif directory is not None and request_target.startswith("/files/"):
        filename = request_target.split("/")[-1]

        try:
            with open(f"{directory}/{filename}", "r", encoding="utf-8") as file:
                content = file.read()
                print(content)
        except FileNotFoundError:
            content = None
            print("File was not found.")

        if content is not None:
            status_line = "HTTP/1.1 200 OK\r\n"
            response_headers = f"Content-Type: application/octet-stream\r\nContent-Length: {len(content)}\r\n\r\n"
            response_body = content

            response = (status_line + response_headers + response_body).encode()
        else:
            response = b"HTTP/1.1 404 Not Found\r\n\r\n"

    else:
        response = b"HTTP/1.1 404 Not Found\r\n\r\n"

    client_socket.sendall(response)
    client_socket.close()


def main():
    print("Logs from your program will appear here!")
    parser = argparse.ArgumentParser()
    parser.add_argument("--directory")
    args = parser.parse_args()

    # makes a listening socket to listen to client
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)

    while True:
        client_socket, _client_address = server_socket.accept()

        thread = threading.Thread(
            target=handle_client, args=(client_socket, args.directory)
        )
        thread.start()

        print("threads:", threading.active_count())


if __name__ == "__main__":
    main()
