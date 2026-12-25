import socket
import ssl
import threading
from pathlib import Path

SERVER_ADDRESS = ("127.0.0.1", 12345)
CERT_DIR = Path(__file__).resolve().parent / "certificates"


def receive_data(ssl_socket, stopped):
    try:
        with ssl_socket.makefile("rb") as reader:
            for data in reader:
                print("\nNhan:", data.decode("utf-8").rstrip("\r\n"), flush=True)
    except (OSError, UnicodeError) as error:
        if not stopped.is_set():
            print("\nLoi nhan tin:", error)
    finally:
        stopped.set()
        print("\nKet noi da dong.", flush=True)


def main():
    try:
        # Trust only the local certificate created for this lab.
        context = ssl.create_default_context(cafile=str(CERT_DIR / "server-cert.crt"))
        context.minimum_version = ssl.TLSVersion.TLSv1_2

        with socket.create_connection(SERVER_ADDRESS, timeout=10) as raw_socket:
            with context.wrap_socket(raw_socket, server_hostname="localhost") as ssl_socket:
                ssl_socket.settimeout(None)
                print("Da ket noi SSL/TLS:", ssl_socket.version(), flush=True)
                stopped = threading.Event()
                receive_thread = threading.Thread(
                    target=receive_data, args=(ssl_socket, stopped), daemon=True
                )
                receive_thread.start()
                try:
                    while not stopped.is_set():
                        message = input("Nhap tin nhan (/quit de thoat): ")
                        if message == "/quit" or stopped.is_set():
                            break
                        if message:
                            ssl_socket.sendall((message + "\n").encode("utf-8"))
                except (KeyboardInterrupt, EOFError):
                    pass
                finally:
                    stopped.set()
                    try:
                        ssl_socket.shutdown(socket.SHUT_RDWR)
                    except OSError:
                        pass
                    receive_thread.join(timeout=2)
    except OSError as error:
        print("Loi ket noi SSL/TLS:", error)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
