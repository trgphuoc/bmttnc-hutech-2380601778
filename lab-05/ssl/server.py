import socket
import ssl
import threading
from pathlib import Path

SERVER_ADDRESS = ("127.0.0.1", 12345)
CERT_DIR = Path(__file__).resolve().parent / "certificates"
clients = set()
clients_lock = threading.Lock()
broadcast_lock = threading.Lock()


def broadcast(sender, data):
    # Each line is sent to all connected clients except its sender.
    with broadcast_lock:
        with clients_lock:
            recipients = list(clients - {sender})
        for client in recipients:
            try:
                client.sendall(data)
            except OSError:
                with clients_lock:
                    clients.discard(client)
                try:
                    client.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass


def handle_client(raw_socket, address, context):
    client_socket = None
    try:
        raw_socket.settimeout(10)
        client_socket = context.wrap_socket(raw_socket, server_side=True)
        client_socket.settimeout(None)
        with clients_lock:
            clients.add(client_socket)
        print("Da ket noi voi:", address, "|", client_socket.version(), flush=True)

        # TCP/TLS is a byte stream: a newline marks each complete message.
        with client_socket.makefile("rb") as reader:
            for data in reader:
                message = data.decode("utf-8").rstrip("\r\n")
                print("Nhan:", message, flush=True)
                broadcast(client_socket, data)
    except (OSError, UnicodeError) as error:
        print("Loi ket noi:", address, error, flush=True)
    finally:
        if client_socket is not None:
            with clients_lock:
                clients.discard(client_socket)
            client_socket.close()
        else:
            raw_socket.close()
        print("Da ngat ket noi:", address, flush=True)


def main():
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    try:
        context.load_cert_chain(
            certfile=str(CERT_DIR / "server-cert.crt"),
            keyfile=str(CERT_DIR / "server-key.key"),
        )
    except OSError as error:
        print("Khong doc duoc chung chi/khoa. Hay chay certificates/make-cert.bat:", error)
        return 1

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind(SERVER_ADDRESS)
            server_socket.listen(5)
            print("Server dang cho ket noi tai localhost:12345...", flush=True)
            while True:
                raw_socket, address = server_socket.accept()
                threading.Thread(
                    target=handle_client,
                    args=(raw_socket, address, context),
                    daemon=True,
                ).start()
    except KeyboardInterrupt:
        print("\nServer da dung.")
    except OSError as error:
        print("Loi server:", error)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
