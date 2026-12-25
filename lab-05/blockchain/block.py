import hashlib
import json
from copy import deepcopy


class Block:
    def __init__(self, index, previous_hash, timestamp, transactions, proof):
        self.index = index
        self.previous_hash = previous_hash
        self.timestamp = timestamp
        self.transactions = deepcopy(transactions)
        self.proof = proof
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Serialize consistently before hashing with SHA-256.
        data = {
            "index": self.index,
            "previous_hash": self.previous_hash,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "proof": self.proof,
        }
        binary = json.dumps(data, sort_keys=True, ensure_ascii=False,
                            separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(binary).hexdigest()
