from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad

import socket
import threading

HOST = "127.0.0.1"
PORT = 12345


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


# Initialize client socket
client_socket = socket.socket(
    socket.AF_INET, socket.SOCK_STREAM
)

client_socket.connect((HOST, PORT))

# Generate RSA key pair
client_key = RSA.generate(2048)

# Receive server public key
server_public_key = RSA.import_key(
    receive_packet(client_socket)
)

# Send client public key
send_packet(
    client_socket,
    client_key.publickey().export_key()
)

# Receive encrypted AES key
encrypted_aes_key = receive_packet(client_socket)

# Decrypt AES key using RSA private key
cipher_rsa = PKCS1_OAEP.new(client_key)

aes_key = cipher_rsa.decrypt(encrypted_aes_key)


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


# Function to receive messages
def receive_messages():

    try:

        while True:

            encrypted_message = receive_packet(client_socket)

            decrypted_message = decrypt_message(
                aes_key, encrypted_message
            )

            print("\nReceived:", decrypted_message)

    except (OSError, EOFError, ValueError):

        print("\nDisconnected from server.")


# Start receiving thread
receive_thread = threading.Thread(
    target=receive_messages,
    daemon=True
)

receive_thread.start()

print("Connected to server successfully!")
print("AES key received successfully!")


# Send messages from client
try:

    while True:

        message = input("Enter message ('exit' to quit): ")

        encrypted_message = encrypt_message(
            aes_key, message
        )

        send_packet(client_socket, encrypted_message)

        if message == "exit":
            break

except (KeyboardInterrupt, OSError):

    print("\nClient stopped.")

finally:

    client_socket.close()
