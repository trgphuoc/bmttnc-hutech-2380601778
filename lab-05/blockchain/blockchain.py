import hashlib
import time
from block import Block


class Blockchain:
    def __init__(self):
        self.chain = []
        self.current_transactions = []
        self.create_block(proof=1, previous_hash="0")

    def create_block(self, proof, previous_hash):
        block = Block(len(self.chain) + 1, previous_hash, time.time(),
                      self.current_transactions, proof)
        self.current_transactions = []
        self.chain.append(block)
        return block

    def get_previous_block(self):
        return self.chain[-1]

    @staticmethod
    def valid_proof(previous_proof, proof):
        operation = str(proof**2 - previous_proof**2).encode()
        return hashlib.sha256(operation).hexdigest().startswith("0000")

    def proof_of_work(self, previous_proof):
        new_proof = 1
        while not self.valid_proof(previous_proof, new_proof):
            new_proof += 1
        return new_proof

    def add_transaction(self, sender, receiver, amount):
        self.current_transactions.append({
            "sender": sender, "receiver": receiver, "amount": amount
        })
        return self.get_previous_block().index + 1

    def is_chain_valid(self, chain):
        if not chain:
            return False
        genesis = chain[0]
        if (genesis.index != 1 or genesis.previous_hash != "0"
                or genesis.proof != 1 or genesis.transactions):
            return False

        for i, block in enumerate(chain):
            if block.index != i + 1 or block.hash != block.calculate_hash():
                return False
            if i:
                previous = chain[i - 1]
                if (block.previous_hash != previous.hash
                        or not self.valid_proof(previous.proof, block.proof)):
                    return False
        return True
