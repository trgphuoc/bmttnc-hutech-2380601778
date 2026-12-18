from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

import socket
import threading

HOST = "127.0.0.1"
PORT = 12345

# Initialize server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

# Generate RSA key pair
server_key = RSA.generate(2048)

# List of connected clients
clients = []
clients_lock = threading.Lock()


def send_packet(sock, data):
    sock.sendall(len(data).to_bytes(4, "big") + data)


def receive_exact(sock, size):
    data = b""

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise EOFError("Connection closed")

        data += chunk

    return data


def receive_packet(sock):
    size = int.from_bytes(receive_exact(sock, 4), "big")

    if size > 1048576:
        raise ValueError("Packet too large")

    return receive_exact(sock, size)


# Function to encrypt message
def encrypt_message(key, message):

    cipher = AES.new(key, AES.MODE_CBC)

    ciphertext = cipher.encrypt(
        pad(message.encode(), AES.block_size)
    )

    return cipher.iv + ciphertext


# Function to decrypt message
def decrypt_message(key, encrypted_message):

    iv = encrypted_message[:AES.block_size]

    ciphertext = encrypted_message[AES.block_size:]

    cipher = AES.new(key, AES.MODE_CBC, iv)

    decrypted_message = unpad(
        cipher.decrypt(ciphertext), AES.block_size
    )

    return decrypted_message.decode()


# Function to handle client connection
def handle_client(client_socket, client_address):

    print(f"Connected with {client_address}")

    try:

        # Send server public key
        send_packet(
            client_socket,
            server_key.publickey().export_key()
        )

        # Receive client public key
        client_received_key = RSA.import_key(
            receive_packet(client_socket)
        )

        # Generate AES key
        aes_key = get_random_bytes(16)

        # Encrypt AES key using RSA
        cipher_rsa = PKCS1_OAEP.new(client_received_key)

        encrypted_aes_key = cipher_rsa.encrypt(aes_key)

        send_packet(client_socket, encrypted_aes_key)

        with clients_lock:
            clients.append((client_socket, aes_key))

        while True:

            encrypted_message = receive_packet(client_socket)

            decrypted_message = decrypt_message(
                aes_key, encrypted_message
            )

            print(
                f"Received from {client_address}: "
                f"{decrypted_message}"
            )

            if decrypted_message == "exit":
                break

            # Send message to other clients
            with clients_lock:
                for client, key in clients:

                    if client != client_socket:

                        encrypted = encrypt_message(
                            key, decrypted_message
                        )

                        try:
                            send_packet(client, encrypted)
                        except OSError:
                            pass

    except (OSError, EOFError, ValueError) as e:
        print(f"Connection ended: {e}")

    finally:

        with clients_lock:
            clients[:] = [
                item for item in clients
                if item[0] != client_socket
            ]

        client_socket.close()

        print(f"Connection with {client_address} closed")


# Accept and handle client connections
print(f"Server is running on {HOST}:{PORT}")
print("Waiting for clients...")

try:

    while True:

        client_socket, client_address = server_socket.accept()

        client_thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address),
            daemon=True
        )

        client_thread.start()

except KeyboardInterrupt:
    print("\nServer stopped.")

finally:
    server_socket.close()
