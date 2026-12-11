import ecdsa
from pathlib import Path


class ECCCipher:

    def __init__(self):
        self.keys_dir = Path(__file__).resolve().parent / "keys"
        self.keys_dir.mkdir(parents=True, exist_ok=True)

    # GENERATE KEYS
    def generate_keys(self):

        sk = ecdsa.SigningKey.generate()
        vk = sk.get_verifying_key()

        with open(self.keys_dir / "privateKey.pem", "wb") as p:
            p.write(sk.to_pem())

        with open(self.keys_dir / "publicKey.pem", "wb") as p:
            p.write(vk.to_pem())

    # LOAD KEYS
    def load_keys(self):

        with open(self.keys_dir / "privateKey.pem", "rb") as p:
            sk = ecdsa.SigningKey.from_pem(p.read())

        with open(self.keys_dir / "publicKey.pem", "rb") as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())

        return sk, vk

    # SIGN
    def sign(self, message, key):

        return key.sign(message.encode("utf-8"))

    # VERIFY
    def verify(self, message, signature, key):

        try:
            return key.verify(
                signature,
                message.encode("utf-8")
            )

        except ecdsa.BadSignatureError:
            return False
