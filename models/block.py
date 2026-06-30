from datetime import datetime
import hashlib


class Block:

    def __init__(
            self,
            index,
            dataset_name,
            dataset_hash,
            previous_hash):

        self.index = index

        self.timestamp = datetime.now()

        self.dataset_name = dataset_name

        self.dataset_hash = dataset_hash

        self.previous_hash = previous_hash

        self.current_hash = self.calculate_hash()

    def calculate_hash(self):

        block_data = (
            str(self.index)
            + str(self.timestamp)
            + self.dataset_name
            + self.dataset_hash
            + self.previous_hash
        )

        return hashlib.sha256(
            block_data.encode()
        ).hexdigest()
