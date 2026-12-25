from copy import deepcopy
from blockchain import Blockchain


def main():
    my_blockchain = Blockchain()
    my_blockchain.add_transaction("Alice", "Bob", 10)
    my_blockchain.add_transaction("Bob", "Charlie", 5)
    my_blockchain.add_transaction("Charlie", "Alice", 3)

    previous_block = my_blockchain.get_previous_block()
    new_proof = my_blockchain.proof_of_work(previous_block.proof)
    previous_hash = previous_block.hash
    my_blockchain.add_transaction("Genesis", "Miner", 1)
    my_blockchain.create_block(new_proof, previous_hash)

    for block in my_blockchain.chain:
        print(f"Block #{block.index}")
        print("Timestamp:", block.timestamp)
        print("Transactions:", block.transactions)
        print("Proof:", block.proof)
        print("Previous Hash:", block.previous_hash)
        print("Hash:", block.hash)
        print("----------------------------------")

    print("Is Blockchain Valid:", my_blockchain.is_chain_valid(my_blockchain.chain))

    # Change only a copy to demonstrate detection of tampering.
    tampered_chain = deepcopy(my_blockchain.chain)
    tampered_chain[1].transactions[0]["amount"] = 999
    print("Is Tampered Blockchain Valid:", my_blockchain.is_chain_valid(tampered_chain))


if __name__ == "__main__":
    main()
