from models.block import Block


class Blockchain:

    def __init__(self):

        self.chain = []

        self.create_genesis_block()

    def create_genesis_block(self):

        genesis_block = Block(
            0,
            "Genesis Block",
            "0",
            "0"
        )

        self.chain.append(genesis_block)

    def get_latest_block(self):

        return self.chain[-1]

    def add_block(self, dataset_name, dataset_hash):

        previous_block = self.get_latest_block()

        new_block = Block(
            len(self.chain),
            dataset_name,
            dataset_hash,
            previous_block.current_hash
        )

        self.chain.append(new_block)

    def is_chain_valid(self):

        for i in range(1, len(self.chain)):

            current = self.chain[i]

            previous = self.chain[i - 1]

            if current.current_hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.current_hash:
                return False

        return True
