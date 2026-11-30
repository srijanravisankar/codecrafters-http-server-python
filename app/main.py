# a server machine (different from a HTTP server, an app) can run several apps. (same for a client machine)
# each app listens on its own port number
# a client app connects to an app's port (in our case, the app is HTTP server); both ends get a socket
# the app has one listening socket to wait for new clients, plus a separate socket per client
import socket


def main():
    print("Logs from your program will appear here!")

    # 127.0.0.1 (localhost): app listens strictly to loopback interface or localhost (same device), completely invisible to the outside network
    # 192.168.1.5: app listens to local Wi-Fi or home network interface so other local devices can find it
    # 0.0.0.0: app listens for connections on all of its available network interfaces in the machine at once

    # makes a listening socket to listen to client
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    client_socket, _address = server_socket.accept()
    client_socket.sendall(b"HTTP/1.1 200 OK\r\n\r\n")
    client_socket.close()


if __name__ == "__main__":
    main()
