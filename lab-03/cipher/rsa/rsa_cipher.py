import rsa
from pathlib import Path


class RSACipher:

    def __init__(self):
        self.keys_dir = Path(__file__).resolve().parent / "keys"

        self.keys_dir.mkdir(parents=True, exist_ok=True)

    def generate_keys(self):
        public_key, private_key = rsa.newkeys(2048)

        with open(self.keys_dir / "publicKey.pem", "wb") as f:
            f.write(public_key.save_pkcs1("PEM"))

        with open(self.keys_dir / "privateKey.pem", "wb") as f:
            f.write(private_key.save_pkcs1("PEM"))

    def load_keys(self):
        with open(self.keys_dir / "publicKey.pem", "rb") as f:
            public_key = rsa.PublicKey.load_pkcs1(f.read())

        with open(self.keys_dir / "privateKey.pem", "rb") as f:
            private_key = rsa.PrivateKey.load_pkcs1(f.read())

        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode("utf-8"), key)

    def decrypt(self, ciphertext, key):
        return rsa.decrypt(ciphertext, key).decode("utf-8")

    def sign(self, message, private_key):
        return rsa.sign(
            message.encode("utf-8"),
            private_key,
            "SHA-256"
        )

    def verify(self, message, signature, public_key):
        try:
            rsa.verify(
                message.encode("utf-8"),
                signature,
                public_key
            )
            return True

        except rsa.VerificationError:
            return False
